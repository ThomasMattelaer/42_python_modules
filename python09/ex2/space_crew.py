from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from enum import Enum


class CrewRank(Enum):
    CADET = "cadet"
    OFFICIER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: CrewRank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1, le=1000)

    @model_validator(mode="after")
    def valid_data(self) -> "SpaceMission":
        if not (self.mission_id.startswith("M")):
            raise ValueError("Mission ID must start with a 'M'")
        valid = False
        experienced = 0
        active = True
        for member in self.crew:
            if (member.years_experience >= 5):
                experienced += 1
            if (member.rank == CrewRank.CAPTAIN
                    or member.rank == CrewRank.COMMANDER):
                valid = True
            if not (member.is_active):
                active = False
        if not (valid):
            raise ValueError("Mission must have at least one Commander"
                             + " or Captain")
        if (self.duration_days > 365 and experienced/len(self.crew) < 0.5):
            raise ValueError("The crew needs at least 5years of experience for"
                             + " long mission")
        if not (active):
            raise ValueError("All CrewMember needs to be active")
        return self


if __name__ == "__main__":
    try:
        sarah = CrewMember(
            member_id="001",
            name="Sarah Connor",
            rank=CrewRank.COMMANDER,
            age=18,
            specialization="Mission Command",
            years_experience=5
        )
        alice = CrewMember(
            member_id="003",
            name="Alice Johnson",
            rank=CrewRank.OFFICIER,
            age=18,
            specialization="Engineering",
            years_experience=5
        )
        john = CrewMember(
            member_id="002",
            name="John Smith",
            rank=CrewRank.LIEUTENANT,
            age=25,
            specialization="Navigating",
            years_experience=5
        )
        space_mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishement",
            destination="Mars",
            launch_date=datetime(2027, 5, 30),
            duration_days=900,
            crew=[sarah, john, alice],
            budget_millions=250
        )
    except ValidationError as e:
        print(f"\nExpected Validation error:\n{e.errors()[0]['msg']}")
    print("Space Mission Crew Validation")
    print("=================================")
    print("Valid mission created:")
    print(f"Mission: {space_mission.mission_name}")
    print(f"ID: {space_mission.mission_id}")
    print(f"Destination: {space_mission.destination}")
    print(f"Duration: {space_mission.duration_days} days")
    print(f"Budget: ${space_mission.budget_millions}M")
    print(f"Crew Size: {len(space_mission.crew)}")
    print("Crew Members:")
    for member in space_mission.crew:
        print(f"- {member.name} ({member.rank.value})"
              + f" - {member.specialization}")
    print("\n=================================")
    try:
        space_mission2 = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishement",
            destination="Mars",
            launch_date=datetime(2027, 5, 30),
            duration_days=900,
            crew=[john, alice],
            budget_millions=250
        )
    except ValidationError as e:
        print(f"Expected Validation error:\n{e.errors()[0]['ctx']['error']}")
