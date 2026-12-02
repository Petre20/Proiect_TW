from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from app.schemas.common import ISODate


ResourceId = Annotated[int, Field(strict=True, gt=0, le=9_223_372_036_854_775_807)]
Target = Annotated[Decimal, Field(gt=0, max_digits=10, decimal_places=2, allow_inf_nan=False)]
Unit = Literal["sessions", "minutes", "km", "days"]
Period = Literal["daily", "weekly", "monthly", "custom"]
Name = Annotated[str, Field(min_length=1, max_length=150)]


class GoalFields(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: Name | None = None
    activity_type_id: ResourceId | None = None
    habit_id: ResourceId | None = None
    target_value: Target | None = None
    target_unit: Unit | None = None
    period: Period | None = None
    start_date: ISODate | None = None
    end_date: ISODate | None = None
    is_active: bool | None = Field(default=None, strict=True)

    @field_validator("name", mode="before")
    @classmethod
    def normalize_name(cls, value: object) -> object:
        return value.strip() if isinstance(value, str) else value

    @field_validator("target_value", mode="before")
    @classmethod
    def reject_boolean_target(cls, value: object) -> object:
        if isinstance(value, bool):
            raise ValueError("The target must be a positive number.")
        return value


class GoalCreate(GoalFields):
    name: Name
    target_value: Target
    target_unit: Unit
    period: Period
    start_date: ISODate
    is_active: bool = Field(default=True, strict=True)

    @model_validator(mode="after")
    def validate_configuration(self) -> "GoalCreate":
        if self.activity_type_id is not None and self.habit_id is not None:
            raise ValueError("Choose an activity type or a habit, not both.")
        if self.habit_id is not None:
            if self.target_unit != "days":
                raise ValueError("Habit goals must use days.")
        elif self.target_unit == "days":
            raise ValueError("Activity goals must use sessions, minutes or km.")
        if self.target_unit != "km" and self.target_value != self.target_value.to_integral_value():
            raise ValueError("Sessions, minutes and days require a whole target.")
        if self.end_date is not None and self.end_date < self.start_date:
            raise ValueError("The end date cannot be before the start date.")
        if self.period == "custom" and self.end_date is None:
            raise ValueError("Custom goals require an end date.")
        return self


class GoalUpdate(GoalFields):
    @model_validator(mode="before")
    @classmethod
    def validate_patch(cls, value: object) -> object:
        if isinstance(value, dict):
            if not value:
                raise ValueError("Send at least one field to update.")
            for field in ("name", "target_value", "target_unit", "period", "start_date", "is_active"):
                if field in value and value[field] is None:
                    raise ValueError(f"The {field} field cannot be null.")
        return value


class GoalOutput(GoalCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime


class GoalProgress(BaseModel):
    goal_id: int
    period_start: date
    period_end: date
    current_value: Decimal
    target_value: Decimal
    target_unit: Unit
    progress_percent: Decimal
    is_completed: bool
