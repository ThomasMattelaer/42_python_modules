from pydantic import BaseModel, Field, model_validator, ValidationError
from typing import Optional
from datetime import datetime
from enum import Enum


class ContactType(Enum):
    RADIO = "radio"
    VISUAL = "Visual"
    PHYSICAL = "Physical"
    TELEPATHIC = "Telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0, le=10)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(default="", max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def valide_data(self) -> "AlienContact":
        if not (self.contact_id.startswith("AC")):
            raise ValueError(f"{self.contact_type} contact needs to start with"
                             + " 'AC'")
        elif (self.contact_type == ContactType.PHYSICAL
              and not self.is_verified):
            raise ValueError(f"{self.contact_type} contact needs to"
                             + " be verified")
        elif (self.contact_type == ContactType.TELEPATHIC
              and self.witness_count < 3):
            raise ValueError(f"{self.contact_type.value} contact requires"
                             + " at least 3 witnesses")
        elif (self.signal_strength > 7.0 and self.message_received == ""):
            raise ValueError(f"{self.contact_type} contact requires a message")
        else:
            return self


if __name__ == "__main__":
    try:
        alienc_contact = AlienContact(
            contact_id="AC_2024_001",
            contact_type=ContactType.RADIO,
            location="Area 51, Nevada",
            timestamp=datetime(2026, 5, 25),
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received="Greetings from Zeta Reticulia"
        )
    except ValidationError as e:
        print(f"\nExpected Validation error:\n{e.errors()[0]['msg']}")
    print("Alien contact log validation")
    print("=================================")
    print("Valid contact report:")
    print(f"ID: {alienc_contact.contact_id}")
    print(f"Type: {alienc_contact.contact_type.value}")
    print(f"Location: {alienc_contact.location}")
    print(f"Signal: {alienc_contact.signal_strength}/10")
    print(f"Duration: {alienc_contact.duration_minutes} minutes")
    print(f"Message: {alienc_contact.message_received}")
    print("\n=================================")
    try:
        alien_contact = AlienContact(
            contact_id="AC_2024_001",
            contact_type=ContactType.TELEPATHIC,
            location="Area 51, Nevada",
            timestamp=datetime(2026, 5, 25),
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=2,
            message_received="Greetings from Zeta Reticulia"
        )
    except ValidationError as e:
        print(f"Expected Validation error:\n{e.errors()[0]['ctx']['error']}")
