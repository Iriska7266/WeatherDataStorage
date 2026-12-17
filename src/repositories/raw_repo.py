from sqlalchemy import select
from sqlalchemy.orm import Session
from typing import Generator

from src.db_connect.raw_db import get_db
from src.DTO.raw_dto import RawCityDTO, RawRecordDTO
from src.ORM.raw_orm import Record, City


class RawRepository:
    @staticmethod
    def get_records() -> Generator[RawRecordDTO, None, None]:
        with get_db() as db:
            db: Session
            stmt = select(Record)
            records = db.execute(statement=stmt).scalars().all()
            for record in records:
                yield RawRecordDTO.from_orm(record)

    @staticmethod
    def get_cities() -> Generator[RawCityDTO, None, None]:
        with get_db() as db:
            db: Session
            stmt = select(City)
            cities = db.execute(statement=stmt).scalars().all()
            for city in cities:
                yield RawCityDTO.from_orm(city)

    @staticmethod
    def add_city(city: RawCityDTO) -> int:
        with get_db() as db:
            db:Session
            new_city = City(
                city_name=city.city_name,
                latitude=city.latitude,
                longitude=city.longitude,
                timezone=city.timezone
            )

            db.add(new_city)
            db.commit()
            db.refresh(new_city)
            return new_city.city_id

    @staticmethod
    def add_records(records_data: list[RawRecordDTO]) -> int:
        with get_db() as db:
            db: Session
            
            new_records = [
                Record(
                    record_datetime=record_data.record_datetime,
                    temperature=record_data.temperature,
                    humidity=record_data.humidity,
                    wind_speed=record_data.wind_speed,
                    wind_direction_degree=record_data.wind_direction_degree,
                    wind_direction_str=record_data.wind_direction_str,
                    precipitation_total=record_data.precipitation_total,
                    surface_pressure=record_data.surface_pressure,
                    rainfall=record_data.rainfall,
                    snowfall=record_data.snowfall,
                    city_id=record_data.city_id
                )
                for record_data in records_data
            ]

            db.add_all(new_records)
            db.commit()
            return len(new_records)