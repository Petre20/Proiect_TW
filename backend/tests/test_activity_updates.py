from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import pytest
from pydantic import ValidationError

from app.schemas.activities import ActivityUpdate


def test_update_excludes_omitted_fields_and_normalizes_notes():
    update = ActivityUpdate(duration_minutes=45, notes="  Test  ")
    assert update.model_dump(exclude_unset=True) == {
        "duration_minutes": 45,
        "notes": "Test",
    }


def test_update_can_explicitly_clear_optional_fields():
    fields = {
        "start_time": None,
        "duration_minutes": None,
        "distance_km": None,
        "intensity": None,
        "notes": None,
    }
    assert ActivityUpdate(**fields).model_dump(exclude_unset=True) == fields


def test_update_accepts_changing_type_and_date():
    update = ActivityUpdate(activity_type_id=3, activity_date="2024-02-29")
    assert update.model_dump(exclude_unset=True) == {
        "activity_type_id": 3,
        "activity_date": date(2024, 2, 29),
    }


@pytest.mark.parametrize("payload", [
    {},
    {"activity_type_id": None},
    {"activity_date": None},
    {"activity_type_id": 0},
    {"activity_date": "0"},
    {"activity_date": "2026-02-30"},
    {"duration_minutes": 0},
    {"distance_km": "1.234"},
    {"start_time": "09:30:00+02:00"},
    {"intensity": "invalid"},
    {"user_id": 999},
])
def test_update_rejects_invalid_changes(payload):
    with pytest.raises(ValidationError):
        ActivityUpdate(**payload)


def test_update_rejects_future_date():
    tomorrow = datetime.now(ZoneInfo("Europe/Bucharest")).date() + timedelta(days=1)
    with pytest.raises(ValidationError, match="cannot be in the future"):
        ActivityUpdate(activity_date=tomorrow.isoformat())
