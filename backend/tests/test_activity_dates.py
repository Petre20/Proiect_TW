from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import pytest
from pydantic import ValidationError

from app.schemas.activities import ActivityCreate


@pytest.mark.parametrize("value", [
    "0", 0, 0.0, True, None, "1700000000", "20261129",
    "2026-1-01", "2026-02-30", "2026-11-29T00:00:00",
    "2026-W01-1", " 2026-11-29 ", datetime(2026, 1, 1),
])
def test_activity_date_rejects_timestamps_and_non_iso_dates(value):
    with pytest.raises(ValidationError):
        ActivityCreate(activity_type_id=1, activity_date=value)


@pytest.mark.parametrize("value", ["1970-01-01", "2024-02-29"])
def test_activity_date_accepts_explicit_calendar_dates(value):
    activity = ActivityCreate(activity_type_id=1, activity_date=value)
    assert activity.activity_date == date.fromisoformat(value)


def test_activity_date_accepts_today_as_iso_string_or_python_date():
    today = datetime.now(ZoneInfo("Europe/Bucharest")).date()
    for value in (today.isoformat(), today):
        activity = ActivityCreate(activity_type_id=1, activity_date=value)
        assert activity.activity_date == today


def test_activity_date_still_rejects_future_dates():
    tomorrow = datetime.now(ZoneInfo("Europe/Bucharest")).date() + timedelta(days=1)
    with pytest.raises(ValidationError, match="cannot be in the future"):
        ActivityCreate(activity_type_id=1, activity_date=tomorrow.isoformat())
