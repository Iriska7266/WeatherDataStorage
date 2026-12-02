from sqlalchemy import select
from sqlalchemy.orm import Session
from typing import Generator

from src.db_connect.raw_db import get_db
from src.DTO.raw_dto import RawCityDTO, RawRecordDTO
from src.ORM.raw_orm import Record


class RawCityRepository:
    def __init__(self, city: RawCityDTO) -> None:
        self.city = city

    def get_city_records(self) -> Generator[RawRecordDTO]:
        with get_db() as db:
            db: Session
            stmt = select(Record).where(Record.city_id == self.city.city_id)
            records = db.execute(statement=stmt).scalars().all()
            for record in records:
                yield RawRecordDTO.from_orm(record)

    def add_record_to_city(self, record_data: RawRecordDTO):
        with get_db() as db:
            db: Session
            new_record = Record(
                recrd_id=record_data.record_id,
                record_datetime=record_data.record_datetime,
                temperature=record_data.temperature,
                humidity=record_data.humidity,
                wind_speed=record_data.wind_speed,
                wind_direction_degree=record_data.wind_direction_degree,
                wind_direction_str=record_data.wind_direction_str,
                precipitation_total=record_data.precipitation_total,
                surface_pressure=record_data.surface_pressure,
                rainfall=record_data.rainfall,
                snowfall=record_data.snowfall
            )
            db.add(new_record)
            db.commit()
            db.refresh(new_record)