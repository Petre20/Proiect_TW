from datetime import date
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.schemas.common import ISODate


Grouping = Literal["day", "week", "month"]


class StatisticsQuery(BaseModel):
    model_config = ConfigDict(extra="forbid")

    start_date: ISODate | None = None
    end_date: ISODate | None = None
    group_by: Grouping = "day"
    activity_type_id: int | None = Field(default=None, gt=0, le=9_223_372_036_854_775_807)

    @model_validator(mode="after")
    def validate_interval(self) -> "StatisticsQuery":
        if (self.start_date is None) != (self.end_date is None):
            raise ValueError("Send both start_date and end_date, or neither.")
        if self.start_date is not None and self.end_date is not None:
            if self.start_date > self.end_date:
                raise ValueError("The start date cannot be after the end date.")
            if (self.end_date - self.start_date).days >= 366:
                raise ValueError("The interval cannot exceed 366 days, including both endpoints.")
        return self


class ActivityMetrics(BaseModel):
    activity_count: int = 0
    duration_minutes: int = 0
    distance_km: Decimal = Decimal("0.00")


class Metrics(ActivityMetrics):
    habit_completion_count: int = 0


class DailyMetrics(Metrics):
    date: date


class PeriodMetrics(Metrics):
    period_start: date
    period_end: date


class ActivityTypeMetrics(ActivityMetrics):
    activity_type_id: int
    activity_type_name: str


class StatisticsOutput(BaseModel):
    start_date: date
    end_date: date
    group_by: Grouping
    activity_type_id: int | None
    summary: Metrics
    series: list[PeriodMetrics]
    daily: list[DailyMetrics]
    by_activity_type: list[ActivityTypeMetrics]
