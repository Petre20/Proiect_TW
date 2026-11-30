from datetime import date, datetime
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from app.schemas.common import validate_iso_date


HabitFrequency = Literal["daily", "selected_days"]
Weekday = Annotated[int, Field(strict=True, ge=1, le=7)]


class HabitCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=150)
    frequency: HabitFrequency
    start_date: date
    weekdays: list[Weekday] = Field(default_factory=list, max_length=7)
    is_active: bool = Field(default=True, strict=True)

    @field_validator("name", mode="before")
    @classmethod
    def normalize_name(cls, value: object) -> object:
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("start_date", mode="before")
    @classmethod
    def validate_start_date_format(cls, value: object) -> object:
        return validate_iso_date(value)

    @field_validator("weekdays")
    @classmethod
    def validate_weekdays(cls, value: list[int]) -> list[int]:
        if len(value) != len(set(value)):
            raise ValueError("Zilele programate nu pot contine duplicate.")
        return sorted(value)

    @model_validator(mode="after")
    def validate_schedule(self) -> "HabitCreate":
        if self.frequency == "daily" and self.weekdays:
            raise ValueError(
                "Pentru daily, lista weekdays trebuie sa fie goala."
            )
        if self.frequency == "selected_days" and not self.weekdays:
            raise ValueError(
                "Pentru selected_days, selecteaza cel putin o zi."
            )
        return self


class HabitOutput(BaseModel):
    """Raspuns compus din obicei si zilele programate."""

    id: int
    name: str
    frequency: HabitFrequency
    start_date: date
    is_active: bool
    weekdays: list[Weekday]
    created_at: datetime
