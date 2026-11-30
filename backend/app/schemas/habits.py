from datetime import date, datetime
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from app.schemas.common import ISODate, validate_iso_date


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


class HabitUpdate(BaseModel):
    """Actualizare partiala; programarea completa se valideaza in endpoint."""

    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=150)
    frequency: HabitFrequency | None = None
    start_date: date | None = None
    weekdays: list[Weekday] | None = Field(default=None, max_length=7)
    is_active: bool | None = Field(default=None, strict=True)

    @model_validator(mode="before")
    @classmethod
    def validate_update_fields(cls, value: object) -> object:
        if isinstance(value, dict):
            if not value:
                raise ValueError("Trimite cel putin un camp pentru modificare.")
            for field_name in ("name", "frequency", "start_date", "weekdays", "is_active"):
                if field_name in value and value[field_name] is None:
                    raise ValueError(f"Campul {field_name} nu poate fi null.")
        return value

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


class HabitCompletionOutput(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    habit_id: int
    completion_date: date
    created_at: datetime


class HabitCompletionQuery(BaseModel):
    model_config = ConfigDict(extra="forbid")

    start_date: ISODate | None = None
    end_date: ISODate | None = None

    @model_validator(mode="after")
    def validate_date_range(self) -> "HabitCompletionQuery":
        if (
            self.start_date is not None
            and self.end_date is not None
            and self.start_date > self.end_date
        ):
            raise ValueError("Data de inceput nu poate fi dupa data de sfarsit.")
        return self
