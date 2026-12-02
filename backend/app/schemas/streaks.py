from datetime import date

from pydantic import BaseModel, Field


class StreakOutput(BaseModel):
    current_days: int = Field(ge=0)
    longest_days: int = Field(ge=0)
    as_of_date: date
