from pydantic import BaseModel, Field, ValidationError
from typing import Optional
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(max_length=200, default="")


if __name__ == "__main__":
    try:
        valid_station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime(2026, 5, 25),
            is_operational=True,
            notes="Notes test: this is optional"
        )
    except ValidationError as e:
        print(f"\nExpected Validation error:\n{e.errors()[0]['msg']}")
    print("Space Station Data Validation")
    print("=================================")
    print("Valid Station Created:")
    print(f"ID: {valid_station.station_id}")
    print(f"Name: {valid_station.name}")
    print(f"Crew: {valid_station.crew_size} people")
    print(f"Power: {valid_station.power_level}%")
    print(f"Oxygen: {valid_station.oxygen_level}%")
    if (valid_station.is_operational):
        print("Status: Operational")
    try:
        valid_station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=25,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime(2026, 5, 25),
            is_operational=True,
            notes="Notes test: this is optional"
        )
    except ValidationError as e:
        print(f"\nExpected Validation error:\n{e.errors()[0]['msg']}")
