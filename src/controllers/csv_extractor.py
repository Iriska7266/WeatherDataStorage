import csv
import os
from datetime import datetime
from decimal import Decimal, InvalidOperation
from typing import Generator, Iterable

from dotenv import load_dotenv

from src.DTO.raw_dto import RawCityDTO, RawRecordDTO
from src.repositories.raw_repo import RawRepository


load_dotenv()

REQUIRED_COLUMNS = {
    "date_time",
    "tz_info",
    "city",
    "latitude",
    "longitude",
    "temp_celsius",
    "humidity_percent",
    "wind_speed_kmh",
    "wind_direction_degree",
    "wind_direction_str",
    "precipitation_mm",
    "surface_pressure_hpa",
    "rain_mm",
    "snowfall_mm",
}


class RawExtractor:
    def __init__(self) -> None:
        self.measures_file_path = os.getenv("RAW_FILE_PATH", "measures.csv")

    def get_data_from_csv(self) -> Generator[dict[str, str | None], None, None]:
        with open(self.measures_file_path, encoding="utf-8-sig", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            fieldnames = reader.fieldnames or []
            if len(fieldnames) != len(set(fieldnames)):
                raise ValueError("CSV contains duplicate column names")

            missing_columns = REQUIRED_COLUMNS.difference(fieldnames)
            if missing_columns:
                raise ValueError(
                    f"CSV is missing required columns: {', '.join(sorted(missing_columns))}"
                )

            for row in reader:
                yield row

    @staticmethod
    def _value(row: dict[str, str | None], field: str, row_number: int) -> str:
        value = row.get(field)
        if value is None or not value.strip():
            raise ValueError(f"CSV row {row_number}: '{field}' is empty")
        return value.strip()

    @classmethod
    def _parse_row(
        cls, row: dict[str, str | None], row_number: int
    ) -> tuple[RawCityDTO, RawRecordDTO]:
        if None in row:
            raise ValueError(f"CSV row {row_number}: contains more values than the header")

        def decimal_value(field: str) -> Decimal:
            value = cls._value(row, field, row_number)
            try:
                result = Decimal(value)
            except InvalidOperation as error:
                raise ValueError(
                    f"CSV row {row_number}: '{field}' must be a decimal number"
                ) from error
            if not result.is_finite():
                raise ValueError(f"CSV row {row_number}: '{field}' must be finite")
            return result

        try:
            record_datetime = datetime.fromisoformat(
                cls._value(row, "date_time", row_number)
            )
        except ValueError as error:
            raise ValueError(
                f"CSV row {row_number}: 'date_time' must be an ISO datetime"
            ) from error

        city = RawCityDTO(
            city_id=0,
            city_name=cls._value(row, "city", row_number),
            latitude=decimal_value("latitude"),
            longitude=decimal_value("longitude"),
            timezone=cls._value(row, "tz_info", row_number),
        )
        record = RawRecordDTO(
            record_id=0,
            record_datetime=record_datetime,
            temperature=decimal_value("temp_celsius"),
            humidity=decimal_value("humidity_percent"),
            wind_speed=decimal_value("wind_speed_kmh"),
            wind_direction_degree=decimal_value("wind_direction_degree"),
            wind_direction_str=cls._value(row, "wind_direction_str", row_number),
            precipitation_total=decimal_value("precipitation_mm"),
            surface_pressure=decimal_value("surface_pressure_hpa"),
            rainfall=decimal_value("rain_mm"),
            snowfall=decimal_value("snowfall_mm"),
            city_id=0,
        )
        return city, record

    def write_data_to_db(
        self, rows: Iterable[dict[str, str | None]]
    ) -> tuple[int, int]:
        cities: dict[str, RawCityDTO] = {}
        records: list[tuple[str, RawRecordDTO]] = []

        for row_number, row in enumerate(rows, start=2):
            city, record = self._parse_row(row, row_number)
            cities.setdefault(city.city_name, city)
            records.append((city.city_name, record))

        existing_cities = {city.city_name: city for city in RawRepository.get_cities()}
        added_cities = 0
        city_ids: dict[str, int] = {}
        for city_name, city in cities.items():
            existing_city = existing_cities.get(city_name)
            if existing_city is not None:
                city_ids[city_name] = existing_city.city_id
            else:
                city_ids[city_name] = RawRepository.add_city(city)
                added_cities += 1

        records_by_city: dict[int, list[RawRecordDTO]] = {}
        for city_name, record in records:
            record.city_id = city_ids[city_name]
            records_by_city.setdefault(record.city_id, []).append(record)

        added_records = sum(
            RawRepository.add_records(city_records)
            for city_records in records_by_city.values()
        )
        return added_cities, added_records
