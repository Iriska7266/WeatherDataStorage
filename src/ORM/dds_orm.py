from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import Integer, LargeBinary, DateTime, VARCHAR, ForeignKey, Numeric
from sqlalchemy.dialects.postgresql import TIMESTAMP
from datetime import datetime
from decimal import Decimal


class Base(DeclarativeBase):
    pass

class HubCities(Base):
    __tablename__ = "hub_cities"

    hk_city: Mapped[bytes] = mapped_column(LargeBinary, primary_key=True)
    city_id: Mapped[int] = mapped_column(Integer)
    load_datetime: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    record_source: Mapped[str] = mapped_column(VARCHAR(100))

    satellites: Mapped[list["SatCities"]] = relationship(back_populates="hub_city")

    links: Mapped[list["LinkCitiesRecords"]] = relationship(back_populates="hub_city")

class HubRecords(Base):
    __tablename__ = "hub_records"

    hk_record: Mapped[bytes] = mapped_column(LargeBinary, primary_key=True)
    record_id: Mapped[int] = mapped_column(Integer)
    load_datetime: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    record_source: Mapped[str] = mapped_column(VARCHAR(100))

    satellites: Mapped[list["SatRecordsOpenMeteo"]] = relationship(back_populates="hub_record")

    links: Mapped[list["LinkCitiesRecords"]] = relationship(back_populates="hub_record")

class LinkCitiesRecords(Base):
    __tablename__ = "link_cities_records"

    hk_city_record: Mapped[bytes] = mapped_column(LargeBinary, primary_key=True)
    hk_city: Mapped[bytes] = mapped_column(LargeBinary, ForeignKey("hub_cities.hk_city"))
    hk_record: Mapped[bytes] = mapped_column(LargeBinary, ForeignKey("hub_records.hk_record"))
    load_datetime: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    record_source: Mapped[str] = mapped_column(VARCHAR(100))

    hub_city: Mapped["HubCities"] = relationship(back_populates="links")

    hub_record: Mapped["HubRecords"] = relationship(back_populates="links")

class SatCities(Base):
    __tablename__ = "sat_cities"

    hk_city: Mapped[bytes] = mapped_column(LargeBinary, ForeignKey("hub_cities.hk_city"), primary_key=True)
    load_datetime: Mapped[datetime] = mapped_column(DateTime(timezone=True), primary_key=True)
    city_name: Mapped[str] = mapped_column(VARCHAR(40))
    latitude: Mapped[Decimal] = mapped_column(Numeric(9, 6))
    longitude: Mapped[Decimal] = mapped_column(Numeric(9, 6))
    timezone: Mapped[str] = mapped_column(VARCHAR(6))
    record_source: Mapped[str] = mapped_column(VARCHAR(100))

    hub_city: Mapped["HubCities"] = relationship(back_populates="satellites")

class SatRecordsOpenMeteo(Base):
    __tablename__ = "sat_records_open-meteo"

    hk_record: Mapped[bytes] = mapped_column(LargeBinary, ForeignKey("hub_records.hk_record"), primary_key=True)
    load_datetime: Mapped[datetime] = mapped_column(DateTime(timezone=True), primary_key=True)
    record_datetime: Mapped[datetime] = mapped_column(TIMESTAMP(timezone=False, precision=0))
    temperature: Mapped[Decimal] = mapped_column(Numeric(3, 1))
    humidity: Mapped[Decimal] = mapped_column(Numeric(3, 0))
    wind_speed: Mapped[Decimal] = mapped_column(Numeric(4, 1))
    wind_direction_degree: Mapped[Decimal] = mapped_column(Numeric(3, 0))
    wind_direction_str: Mapped[str] = mapped_column(VARCHAR(2))
    precipitation_total: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    surface_pressure: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    rainfall: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    snowfall: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    record_source: Mapped[str] = mapped_column(VARCHAR(100))

    hub_record: Mapped["HubRecords"] = relationship(back_populates="satellites")






