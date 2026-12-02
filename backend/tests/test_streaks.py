from datetime import date, datetime, timezone
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import BigInteger, Column, Integer, MetaData, Table, create_engine, event, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.config import Settings
from app.database import get_session
from app.dependencies import get_current_user
from app.main import create_app
from app.models import Activity, ActivityType, Habit, HabitCompletion
from app.services.streaks import current_date, streaks_from_dates


@pytest.mark.parametrize("days,today,current,longest", [
    ([], "2026-12-02", 0, 0),
    (["2026-12-02"], "2026-12-02", 1, 1),
    (["2026-12-01"], "2026-12-02", 1, 1),
    (["2026-11-30"], "2026-12-02", 0, 1),
    (["2026-12-03"], "2026-12-02", 0, 0),
    (["2026-11-30", "2026-12-01", "2026-12-02"], "2026-12-02", 3, 3),
    (["2026-12-02", "2026-12-02", "2026-12-01"], "2026-12-02", 2, 2),
    (["2026-11-25", "2026-11-26", "2026-11-27", "2026-12-02"], "2026-12-02", 1, 3),
    (["2026-11-30", "2026-12-02"], "2026-12-02", 1, 1),
    (["2026-12-31", "2027-01-01"], "2027-01-01", 2, 2),
    (["2024-02-28", "2024-02-29", "2024-03-01"], "2024-03-01", 3, 3),
    (["0001-01-01"], "0001-01-01", 1, 1),
    (["9999-12-30", "9999-12-31"], "9999-12-31", 2, 2),
])
def test_calendar_streaks(days, today, current, longest):
    result = streaks_from_dates(map(date.fromisoformat, days), date.fromisoformat(today))
    assert result.current_days == current
    assert result.longest_days == longest
    assert result.as_of_date == date.fromisoformat(today)


def test_clock_uses_bucharest_at_midnight(monkeypatch):
    class FrozenDatetime(datetime):
        @classmethod
        def now(cls, tz=None):
            return datetime(2026, 12, 1, 22, 30, tzinfo=timezone.utc).astimezone(tz)

    monkeypatch.setattr("app.services.streaks.datetime", FrozenDatetime)
    assert current_date() == date(2026, 12, 2)


@pytest.fixture
def api(monkeypatch):
    engine = create_engine("sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False})

    @event.listens_for(engine, "connect")
    def configure(connection, _):
        connection.create_function("btrim", 1, lambda value: value.strip())
        connection.execute("PRAGMA foreign_keys=ON")

    metadata = MetaData()
    users = Table("users", metadata, Column("id", BigInteger, primary_key=True))
    for model in (ActivityType, Activity, Habit, HabitCompletion):
        model.__table__.to_metadata(metadata).c.id.type = Integer()
    metadata.create_all(engine)
    with Session(engine) as db:
        db.execute(users.insert(), [{"id": 7}, {"id": 8}])
        db.add_all([
            ActivityType(id=1, user_id=7, name="Running"),
            ActivityType(id=2, user_id=8, name="Other"),
            Habit(id=1, user_id=7, name="Read", frequency="daily", is_active=False,
                  start_date=date(2026, 12, 3)),
            Habit(id=2, user_id=8, name="Other", frequency="daily", start_date=date(2026, 11, 1)),
        ])
        db.commit()
        settings = Settings(_env_file=None, DATABASE_URL="", database_password="test-only",
                            email_delivery="local", google_enabled=False, r2_enabled=False)
        app = create_app(settings)
        app.dependency_overrides[get_session] = lambda: db
        app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(id=7)
        monkeypatch.setattr("app.services.streaks.current_date", lambda: date(2026, 12, 2))
        with TestClient(app, base_url="http://localhost:8000") as client:
            yield client, db, app
    engine.dispose()


def activity(db, id, day, owner=7):
    db.add(Activity(id=id, user_id=owner, activity_type_id=1 if owner == 7 else 2,
                    activity_date=date.fromisoformat(day)))


def completion(db, day, habit_id=1):
    db.add(HabitCompletion(habit_id=habit_id, completion_date=date.fromisoformat(day)))


def result(client, current, longest):
    response = client.get("/api/streaks")
    assert response.status_code == 200
    assert response.headers["cache-control"] == "no-store"
    assert response.json() == dict(current_days=current, longest_days=longest, as_of_date="2026-12-02")


def test_empty_and_authenticated_only(api):
    client, _, app = api
    result(client, 0, 0)
    app.dependency_overrides.pop(get_current_user)
    assert client.get("/api/streaks").status_code == 401


def test_union_of_sources_deduplicates_and_preserves_inactive_habit_history(api):
    client, db, _ = api
    activity(db, 1, "2026-11-30")
    activity(db, 2, "2026-12-02")
    activity(db, 3, "2026-12-02")
    completion(db, "2026-12-01")
    completion(db, "2026-12-02")
    db.commit()
    # Obiceiul este inactiv si are start_date modificat; bifarile istorice raman eligibile.
    result(client, 3, 3)


def test_future_and_other_user_records_do_not_extend_streak(api):
    client, db, app = api
    activity(db, 1, "2026-12-01")
    activity(db, 2, "2026-12-03")
    activity(db, 3, "2026-11-30", owner=8)
    completion(db, "2026-12-02", habit_id=2)
    completion(db, "2026-12-03")
    db.commit()
    result(client, 1, 1)
    app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(id=8)
    result(client, 1, 1)


def test_recalculates_after_backfill_edit_delete_and_uncheck(api):
    client, db, _ = api
    activity(db, 1, "2026-11-30")
    activity(db, 2, "2026-12-02")
    db.commit()
    result(client, 1, 1)
    completion(db, "2026-12-01")
    db.commit()
    result(client, 3, 3)
    db.get(Activity, 1).activity_date = date(2026, 11, 29)
    db.commit()
    result(client, 2, 2)
    db.delete(db.get(Activity, 2))
    db.commit()
    result(client, 1, 1)
    db.delete(db.scalar(select(HabitCompletion).where(HabitCompletion.habit_id == 1)))
    db.commit()
    result(client, 0, 1)
