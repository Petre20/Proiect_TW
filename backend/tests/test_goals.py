from datetime import date
from decimal import Decimal
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError
from sqlalchemy import BigInteger, Column, Integer, MetaData, Table, create_engine, event, select, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.config import Settings
from app.database import get_session
from app.dependencies import get_current_user
from app.main import create_app
from app.models import Activity, ActivityType, Goal, Habit, HabitCompletion
from app.schemas.goals import GoalCreate, GoalUpdate
from app.services.goals import goal_interval

HEADERS = {"X-Requested-With": "WellTrack"}
BASE = dict(name="Weekly runs", activity_type_id=1, target_value="3",
            target_unit="sessions", period="weekly", start_date="2026-11-30")


@pytest.fixture
def api(monkeypatch):
    engine = create_engine("sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False})

    @event.listens_for(engine, "connect")
    def configure(connection, _):
        connection.create_function("btrim", 1, lambda value: value.strip())
        connection.create_function("trunc", 1, lambda value: int(value))
        connection.execute("PRAGMA foreign_keys=ON")

    metadata = MetaData()
    users = Table("users", metadata, Column("id", BigInteger, primary_key=True))
    for model in (ActivityType, Activity, Habit, HabitCompletion, Goal):
        model.__table__.to_metadata(metadata).c.id.type = Integer()
    metadata.create_all(engine)
    with Session(engine) as db:
        db.execute(users.insert(), [{"id": 7}, {"id": 8}])
        db.add_all([ActivityType(id=1, user_id=7, name="Running"),
                    ActivityType(id=2, user_id=8, name="Other"),
                    ActivityType(id=3, user_id=7, name="Walking"),
                    Habit(id=1, user_id=7, name="Read", frequency="daily", start_date=date(2026, 11, 1), is_active=False)])
        db.commit()
        settings = Settings(_env_file=None, DATABASE_URL="", database_password="test-only",
                            email_delivery="local", google_enabled=False, r2_enabled=False)
        app = create_app(settings)
        app.dependency_overrides[get_session] = lambda: db
        app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(id=7)
        monkeypatch.setattr("app.services.goals.current_date", lambda: date(2026, 12, 2))
        with TestClient(app, base_url="http://localhost:8000", raise_server_exceptions=False) as client:
            yield client, db, app
    engine.dispose()


def create(client, **changes):
    response = client.post("/api/goals", json={**BASE, **changes}, headers=HEADERS)
    assert response.status_code == 201, response.text
    return response.json()


@pytest.mark.parametrize("changes", [
    {"target_value": "0"}, {"target_value": "-1"}, {"target_value": "NaN"},
    {"target_value": "Infinity"}, {"target_value": "100000000"},
    {"target_value": "1.001", "target_unit": "km"}, {"target_value": True},
    {"target_value": "1.5"}, {"target_unit": "days"}, {"habit_id": 1},
    {"activity_type_id": None, "habit_id": 1, "target_unit": "minutes"},
    {"period": "custom"}, {"end_date": "2026-11-01"}, {"start_date": "0"},
    {"start_date": "2026-02-30"}, {"name": "  "}, {"is_active": 1},
    {"user_id": 8}, {"activity_type_id": True},
])
def test_invalid_create(changes):
    with pytest.raises(ValidationError):
        GoalCreate.model_validate({**BASE, **changes})


@pytest.mark.parametrize("patch", [{}, {"target_value": None}, {"start_date": None}, {"is_active": None}, {"extra": 1}])
def test_invalid_patch(patch):
    with pytest.raises(ValidationError):
        GoalUpdate.model_validate(patch)


@pytest.mark.parametrize("period,start,end,today,expected", [
    ("daily", "2026-12-01", None, "2026-12-02", ("2026-12-02", "2026-12-02")),
    ("weekly", "2026-12-02", None, "2026-12-02", ("2026-12-02", "2026-12-06")),
    ("weekly", "2026-12-02", None, "2026-12-07", ("2026-12-07", "2026-12-13")),
    ("weekly", "2026-12-01", None, "2027-01-01", ("2026-12-28", "2027-01-03")),
    ("monthly", "2024-02-01", None, "2024-02-20", ("2024-02-01", "2024-02-29")),
    ("monthly", "2026-12-02", None, "2026-12-20", ("2026-12-02", "2026-12-31")),
    ("weekly", "2026-12-09", None, "2026-12-02", ("2026-12-09", "2026-12-13")),
    ("weekly", "2026-11-01", "2026-11-25", "2026-12-02", ("2026-11-23", "2026-11-25")),
    ("daily", "2026-11-01", "2026-11-25", "2026-12-02", ("2026-11-25", "2026-11-25")),
    ("custom", "2026-11-01", "2026-12-01", "2026-12-02", ("2026-11-01", "2026-12-01")),
    ("weekly", "9999-12-30", None, "9999-12-31", ("9999-12-30", "9999-12-31")),
])
def test_intervals(period, start, end, today, expected):
    goal = Goal(period=period, start_date=date.fromisoformat(start), end_date=date.fromisoformat(end) if end else None)
    assert goal_interval(goal, date.fromisoformat(today)) == tuple(map(date.fromisoformat, expected))


def test_crud_access_and_source_validation(api):
    client, db, app = api
    goal = create(client, name="  Weekly runs  ")
    assert goal["name"] == "Weekly runs" and goal["is_active"] is True
    assert "user_id" not in goal
    id = goal["id"]
    for source in [2, 999]:
        assert client.post("/api/goals", json={**BASE, "activity_type_id": source}, headers=HEADERS).status_code == 404
    patch = client.patch(f"/api/goals/{id}", json={"is_active": False}, headers=HEADERS)
    assert patch.status_code == 200 and Decimal(patch.json()["target_value"]) == 3
    assert client.get("/api/goals?is_active=true").json() == []
    assert len(client.get("/api/goals?is_active=false").json()) == 1
    assert client.delete("/api/activity-types/1", headers=HEADERS).status_code == 409
    assert client.patch(f"/api/goals/{id}", json={"target_unit": "days"}, headers=HEADERS).status_code == 422
    assert client.get(f"/api/goals/{id}").json()["target_unit"] == "sessions"
    switch = client.patch(f"/api/goals/{id}", json={"activity_type_id": None, "habit_id": 1, "target_unit": "days"}, headers=HEADERS)
    assert switch.status_code == 200
    app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(id=8)
    assert client.get("/api/goals").json() == []
    for path in [f"/api/goals/{id}", f"/api/goals/{id}/progress"]:
        assert client.get(path).status_code == 404
    assert client.patch(f"/api/goals/{id}", json={"name": "Other"}, headers=HEADERS).status_code == 404
    assert client.delete(f"/api/goals/{id}", headers=HEADERS).status_code == 404
    app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(id=7)
    assert client.delete(f"/api/goals/{id}", headers=HEADERS).status_code == 204
    assert db.get(Habit, 1) is not None
    assert client.get(f"/api/goals/{id}").status_code == 404
    assert client.delete("/api/activity-types/1", headers=HEADERS).status_code == 204


def seed_activities(db):
    for id, owner, type_id, day, minutes, km in [
        (1, 7, 1, "2026-11-30", 30, "4.50"), (2, 7, 1, "2026-12-02", None, None),
        (3, 7, 3, "2026-12-01", 20, "2.00"), (4, 8, 2, "2026-12-02", 90, "10.00"),
        (5, 7, 1, "2026-11-29", 90, "10.00"),
    ]:
        db.add(Activity(id=id, user_id=owner, activity_type_id=type_id, activity_date=date.fromisoformat(day),
                        duration_minutes=minutes, distance_km=Decimal(km) if km else None))
    db.commit()


@pytest.mark.parametrize("unit,source,expected", [
    ("sessions", 1, "2"), ("minutes", 1, "30"), ("km", 1, "4.50"),
    ("sessions", None, "3"), ("minutes", None, "50"), ("km", None, "6.50"),
])
def test_progress_metrics(api, unit, source, expected):
    client, db, _ = api
    seed_activities(db)
    goal = create(client, target_value="1", target_unit=unit, activity_type_id=source)
    response = client.get(f'/api/goals/{goal["id"]}/progress')
    assert response.status_code == 200, response.text
    progress = response.json()
    assert Decimal(progress["current_value"]) == Decimal(expected)
    assert Decimal(progress["progress_percent"]) == Decimal(expected) * 100
    assert progress["is_completed"] is True


def test_progress_recalculates_and_goal_dates(api):
    client, db, _ = api
    seed_activities(db)
    id = create(client)["id"]
    path = f'/api/goals/{id}/progress'
    assert client.get(path).json()["progress_percent"] == "66.67"
    db.get(Activity, 2).activity_date = date(2026, 11, 29)
    db.commit()
    assert client.get(path).json()["progress_percent"] == "33.33"
    db.delete(db.get(Activity, 1))
    db.commit()
    assert Decimal(client.get(path).json()["current_value"]) == 0
    assert client.patch(f'/api/goals/{id}', json={"start_date": "2026-12-09"}, headers=HEADERS).status_code == 200
    future = client.get(path).json()
    assert future["period_start"] == "2026-12-09" and Decimal(future["current_value"]) == 0
    custom = create(client, period="custom", start_date="2026-11-29", end_date="2026-11-29")
    assert Decimal(client.get(f'/api/goals/{custom["id"]}/progress').json()["current_value"]) == 2


def test_habit_history_counts_even_if_schedule_or_state_changed(api):
    client, db, _ = api
    db.add_all([HabitCompletion(habit_id=1, completion_date=date(2026, 11, 30)),
                HabitCompletion(habit_id=1, completion_date=date(2026, 12, 2))])
    db.commit()
    id = create(client, activity_type_id=None, habit_id=1, target_unit="days", is_active=False)["id"]
    path = f'/api/goals/{id}/progress'
    assert Decimal(client.get(path).json()["current_value"]) == 2
    db.get(Habit, 1).start_date = date(2026, 12, 3)
    db.commit()
    assert Decimal(client.get(path).json()["current_value"]) == 2
    db.delete(db.scalar(select(HabitCompletion).limit(1)))
    db.commit()
    assert Decimal(client.get(path).json()["current_value"]) == 1
    assert client.delete(f'/api/goals/{id}', headers=HEADERS).status_code == 204
    assert db.scalar(select(func.count()).select_from(HabitCompletion)) == 1


def test_mutations_require_csrf_and_auth(api):
    client, _, app = api
    id = create(client)["id"]
    assert client.post("/api/goals", json=BASE).status_code == 403
    assert client.patch(f"/api/goals/{id}", json={"name": "X"}).status_code == 403
    assert client.delete(f"/api/goals/{id}").status_code == 403
    assert client.post("/api/goals", json=BASE, headers={**HEADERS, "Origin": "https://evil.example"}).status_code == 403
    app.dependency_overrides.pop(get_current_user)
    assert client.get("/api/goals").status_code == 401
    assert client.get(f"/api/goals/{id}/progress").status_code == 401
    assert client.post("/api/goals", json=BASE, headers=HEADERS).status_code == 401


def test_database_rejects_cross_owner_source(api):
    _, db, _ = api
    db.add(Goal(user_id=7, **GoalCreate.model_validate({**BASE, "activity_type_id": 2}).model_dump()))
    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()
