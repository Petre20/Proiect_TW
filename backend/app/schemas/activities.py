import re
from datetime import date, datetime, time
from decimal import Decimal
from typing import Literal
from zoneinfo import ZoneInfo

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

def validate_iso_date(value: object) -> object:
    if type(value) is date:
        return value

    if (
        not isinstance(value, str)
        or re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}",
            value,
        ) is None
    ):
        raise ValueError(
            "The date must use the YYYY-MM-DD format."
        )

    return value

class ActivityTypeInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name : str = Field(min_length=1, max_length=100)

    @field_validator("name", mode="before")
    @classmethod
    def normalize_name(cls, value: object) -> object:
        if isinstance(value, str):
            return value.strip()
        return value

class ActivityTypeCreate(ActivityTypeInput):
    pass

class ActivityTypeUpdate(ActivityTypeInput):
    pass

class ActivityTypeOutput(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    created_at: datetime

class ActivityCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    activity_type_id: int = Field(
        gt=0,
        le=9_223_372_036_854_775_807,
    )
    activity_date: date
    start_time: time | None = None
    duration_minutes: int | None = Field(
        default=None,
        gt=0,
        le=2_147_483_647,
    )
    distance_km: Decimal | None = Field(
        default=None,
        gt=0,
        max_digits=8,
        decimal_places=2,
        allow_inf_nan=False,
    )
    intensity: Literal["light", "moderate", "hard"] | None = None
    notes: str | None = Field(default=None, max_length=2000)

    @field_validator("activity_date", mode="before")
    @classmethod
    def validate_activity_date_format(cls, value: object) -> object:
        return validate_iso_date(value)

    @field_validator("activity_date")
    @classmethod
    def validate_activity_date(cls, value: date) -> date:
        today = datetime.now(ZoneInfo("Europe/Bucharest")).date()

        if value > today:
            raise ValueError(
                "The activity date cannot be in the future."
            )

        return value

    @field_validator("start_time")
    @classmethod
    def validate_start_time(cls, value: time | None) -> time | None:
        if value is not None and value.tzinfo is not None:
            raise ValueError(
                "The activity start time must be sent without a time zone."
            )

        return value

    @field_validator("notes")
    @classmethod
    def normalize_notes(cls, value: str | None) -> str | None:
        if value is None:
            return None

        return value.strip() or None

class ActivityOutput(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    activity_type_id: int
    activity_date: date
    start_time: time | None
    duration_minutes: int | None
    distance_km: Decimal | None
    intensity: Literal["light", "moderate", "hard"] | None
    notes: str | None
    created_at: datetime

class ActivityListOutput(BaseModel):
    items: list[ActivityOutput]
    total: int
    page: int
    page_size: int

class ActivityListQuery(BaseModel):
    model_config = ConfigDict(extra="forbid")

    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=20, ge=1, le=100)
    start_date: date | None = None
    end_date: date | None = None
    activity_type_id: int | None = Field(
        default=None,
        gt=0,
        le=9_223_372_036_854_775_807,
    )

    @field_validator("start_date", "end_date", mode="before")
    @classmethod
    def validate_date_format(cls, value: object) -> object:
        if value is None:
            return None

        return validate_iso_date(value)

    @model_validator(mode="after")
    def validate_date_range(self) -> "ActivityListQuery":
        if (
            self.start_date is not None
            and self.end_date is not None
            and self.start_date > self.end_date
        ):
            raise ValueError(
                "The start date cannot be after the end date."
            )

        return self


class ActivityUpdate(ActivityCreate):
    activity_type_id: int | None = Field(
        default=None,
        gt=0,
        le=9_223_372_036_854_775_807,
    )
    activity_date: date | None = None

    @model_validator(mode="before")
    @classmethod
    def validate_update_fields(cls, value: object) -> object:
        if isinstance(value, dict):
            if not value:
                raise ValueError(
                    "Trimite cel putin un camp pentru modificare."
                )

            for field_name in ("activity_type_id", "activity_date"):
                if field_name in value and value[field_name] is None:
                    raise ValueError(
                        f"The {field_name} field cannot be null."
                    )

        return value
