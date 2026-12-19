from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import Integer, SmallInteger, DateTime, VARCHAR, Numeric, Date, ForeignKey
from datetime import datetime, date
from decimal import Decimal

class Base(DeclarativeBase):
    pass

class DimCity(Base):
    __tablename__ = "dim_city"
    __table_args__ = {"schema": "dm"}

    city_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    city_name: Mapped[str] = mapped_column(VARCHAR(40))
    latitude: Mapped[Decimal] = mapped_column(Numeric(9, 6))
    longitude: Mapped[Decimal] = mapped_column(Numeric(9, 6))
    timezone: Mapped[str] = mapped_column(VARCHAR(6))
    load_datetime: Mapped[datetime] = mapped_column(DateTime(timezone=False))

    records: Mapped[list["FactWeatherRecords"]] = relationship(back_populates="city")

class DimDate(Base):
    __tablename__ = "dim_date"
    __table_args__ = {"schema": "dm"}

    date_key: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    full_date: Mapped[date] = mapped_column(Date)
    year: Mapped[int] = mapped_column(SmallInteger)
    quarter: Mapped[int] = mapped_column(SmallInteger)
    month: Mapped[int] = mapped_column(SmallInteger)
    month_name: Mapped[str] = mapped_column(VARCHAR(20))
    day_of_month: Mapped[int] = mapped_column(SmallInteger)
    day_of_week: Mapped[int] = mapped_column(SmallInteger)
    is_weekend: Mapped[int] = mapped_column(SmallInteger)

    records: Mapped[list["FactWeatherRecords"]] = relationship(back_populates="date")

class DimTime(Base):
    __tablename__ = "dim_time"
    __table_args__ = {"schema": "dm"}

    time_key: Mapped[int] = mapped_column(SmallInteger, primary_key=True, autoincrement=False)
    hour_label: Mapped[str] = mapped_column(VARCHAR(5))
    part_of_day: Mapped[str] = mapped_column(VARCHAR(15))

    records: Mapped[list["FactWeatherRecords"]] = relationship(back_populates="time")

class FactWeatherRecords(Base):
    __tablename__ = "fact_weather_records"
    __table_args__ = {"schema": "dm"}

    city_id: Mapped[int] = mapped_column(Integer, ForeignKey("dm.dim_city.city_id"), primary_key=True, autoincrement=False)
    date_key: Mapped[int] = mapped_column(Integer, ForeignKey("dm.dim_date.date_key"))
    time_key: Mapped[int] = mapped_column(Integer, ForeignKey("dm.dim_date.time_key"))
    record_id: Mapped[int] = mapped_column(Integer)
    record_datetime: Mapped[datetime] = mapped_column(DateTime(timezone=False), primary_key=True)
    wind_direction_str: Mapped[str] = mapped_column(VARCHAR(2))
    temperature: Mapped[Decimal] = mapped_column(Numeric(3, 1))
    humidity: Mapped[Decimal] = mapped_column(Numeric(3, 0))
    wind_speed: Mapped[Decimal] = mapped_column(Numeric(4, 1))
    wind_direction_degree: Mapped[Decimal] = mapped_column(Numeric(3, 0))
    precipitation_total: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    surface_pressure: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    rainfall: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    snowfall: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    load_datetime: Mapped[datetime] = mapped_column(DateTime(timezone=False))

    city: Mapped[DimCity] = relationship(back_populates="records")
    date: Mapped[DimDate] = relationship(back_populates="records")
    time: Mapped[DimTime] = relationship(back_populates="records")