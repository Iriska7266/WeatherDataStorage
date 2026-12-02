from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import Identity, DateTime, VARCHAR, ForeignKey, Numeric
from datetime import datetime
from decimal import Decimal


class Base(DeclarativeBase):
    pass


class City(Base):
    __tablename__ = "cities"

    city_id: Mapped[int] = mapped_column(Identity(), primary_key=True)
    city_name: Mapped[str] = mapped_column(VARCHAR(40))
    latitude: Mapped[Decimal] = mapped_column(Numeric(9, 6))
    longitude: Mapped[Decimal] = mapped_column(Numeric(9, 6))
    timezone: Mapped[str] = mapped_column(VARCHAR(6))

    records: Mapped[list["Record"]] = relationship(back_populates=lambda: Record.city)


class Record(Base):
    __tablename__ = "records_open-meteo"
    
    record_id: Mapped[int] = mapped_column(Identity(), primary_key=True)
    record_datetime: Mapped[datetime] = mapped_column(DateTime())
    temperature: Mapped[Decimal] = mapped_column(Numeric(3, 1))
    humidity: Mapped[Decimal] = mapped_column(Numeric(3, 0))
    wind_speed: Mapped[Decimal] = mapped_column(Numeric(4, 1))
    wind_direction_degree: Mapped[Decimal] = mapped_column(Numeric(3, 0))
    wind_direction_str: Mapped[str] = mapped_column(VARCHAR(2))
    precipitation_total: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    surface_pressure: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    rainfall: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    snowfall: Mapped[Decimal] = mapped_column(Numeric(5, 1))

    city_id: Mapped[int] = mapped_column(
                                        ForeignKey(
                                            "cities.city_id",
                                            onupdate="NO ACTION",
                                            ondelete="NO ACTION"
                                            )
                                        )

    city: Mapped["City"] = relationship(back_populates=City.records)
