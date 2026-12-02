from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime

from src.ORM.raw_orm import City, Record


@dataclass
class RawCityDTO:
    city_id: int
    city_name: str
    latitude: Decimal
    longitude: Decimal
    timezone: str

    @classmethod
    def from_orm(cls, city_orm: City):
        return cls(
            city_id=city_orm.city_id,
            city_name=city_orm.city_name,
            latitude=city_orm.latitude,
            longitude=city_orm.longitude,
            timezone=city_orm.timezone
        )

@dataclass
class RawRecordDTO:
    record_id: int
    record_datetime: datetime
    temperature: Decimal
    humidity: Decimal
    wind_speed: Decimal
    wind_direction_degree: Decimal
    wind_direction_str: str
    precipitation_total: Decimal
    surface_pressure: Decimal
    rainfall: Decimal
    snowfall: Decimal
    city_id: int

    @classmethod
    def from_orm(cls, record_orm: Record):
        return cls(
            record_id=record_orm.record_id,
            record_datetime=record_orm.record_datetime,
            temperature=record_orm.temperature,
            humidity=record_orm.humidity,
            wind_speed=record_orm.wind_speed,
            wind_direction_degree=record_orm.wind_direction_degree,
            wind_direction_str=record_orm.wind_direction_str,
            precipitation_total=record_orm.precipitation_total,
            surface_pressure=record_orm.surface_pressure,
            rainfall=record_orm.rainfall,
            snowfall=record_orm.snowfall,
            city_id=record_orm.city_id
        )