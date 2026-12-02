from datetime import date, time
from decimal import Decimal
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
from app.models import Activity, ActivityType, Goal, Habit, HabitCompletion, HabitSchedule
from app.schemas.statistics import DailyMetrics
from app.services.goals import calculate_progress
from app.services.statistics import grouped_metrics


TODAY = date(2026, 12, 2)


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
    for model in (ActivityType, Activity, Habit, HabitSchedule, HabitCompletion, Goal):
        table = model.__table__.to_metadata(metadata)
        if "id" in table.c:
            table.c.id.type = Integer()
    metadata.create_all(engine)
    with Session(engine) as db:
        db.execute(users.insert(), [{"id": 7}, {"id": 8}, {"id": 9}])
        db.add_all([ActivityType(id=1, user_id=7, name="Running"),
                    ActivityType(id=2, user_id=7, name="Walking"),
                    ActivityType(id=3, user_id=8, name="Private type")])
        for id, owner, frequency, start, active in [
            (1, 7, "daily", "2026-11-01", True),
            (2, 7, "selected_days", "2026-11-01", True),
            (3, 7, "selected_days", "2026-11-01", True),
            (4, 7, "daily", "2026-11-01", False),
            (5, 7, "daily", "2026-12-03", True),
            (6, 8, "daily", "2026-11-01", True),
        ]:
            db.add(Habit(id=id, user_id=owner, name=f"Habit {id}", frequency=frequency,
                         start_date=date.fromisoformat(start), is_active=active))
        db.flush()
        db.add_all([HabitSchedule(habit_id=2, weekday=3), HabitSchedule(habit_id=3, weekday=4)])
        db.commit()
        settings = Settings(_env_file=None, DATABASE_URL="", database_password="test-only",
                            email_delivery="local", google_enabled=False, r2_enabled=False)
        app = create_app(settings)
        app.dependency_overrides[get_session] = lambda: db
        app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(id=7)
        monkeypatch.setattr("app.services.statistics.current_date", lambda: TODAY)
        monkeypatch.setattr("app.services.dashboard.current_date", lambda: TODAY)
        with TestClient(app, base_url="http://localhost:8000") as client:
            yield client, db, app
    engine.dispose()


def seed(db):
    for id, owner, type_id, day, minutes, km in [
        (1, 7, 1, "2026-11-30", 30, "4.50"),
        (2, 7, 1, "2026-12-01", None, None),
        (3, 7, 2, "2026-12-02", 20, "2.25"),
        (4, 8, 3, "2026-12-02", 999, "99.00"),
        (5, 7, 1, "2026-11-29", 10, "1.00"),
        (6, 7, 1, "2026-12-03", 999, "99.00"),
    ]:
        db.add(Activity(id=id, user_id=owner, activity_type_id=type_id,
                        activity_date=date.fromisoformat(day), duration_minutes=minutes,
                        distance_km=Decimal(km) if km else None))
    db.add_all([HabitCompletion(habit_id=1, completion_date=TODAY),
                HabitCompletion(habit_id=4, completion_date=date(2026, 12, 1)),
                HabitCompletion(habit_id=6, completion_date=TODAY),
                HabitCompletion(habit_id=1, completion_date=date(2026, 12, 3))])
    for id, owner, start, end, active in [
        (1, 7, "2026-11-30", None, True),
        (2, 7, "2026-11-30", None, False),
        (3, 7, "2026-12-03", None, True),
        (4, 7, "2026-11-01", "2026-12-01", True),
        (5, 8, "2026-11-30", None, True),
        (6, 7, "2026-11-30", "2026-12-02", True),
    ]:
        db.add(Goal(id=id, user_id=owner, name=f"Goal {id}", target_value=Decimal(2),
                    target_unit="sessions", period="weekly", start_date=date.fromisoformat(start),
                    end_date=date.fromisoformat(end) if end else None, is_active=active))
    db.commit()


def get(client, path):
    response = client.get(path)
    assert response.status_code == 200, response.text
    assert response.headers["cache-control"] == "no-store"
    return response.json()


def test_empty_dashboard_and_default_statistics(api):
    client, _, app = api
    app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(id=9)
    dashboard = get(client, "/api/dashboard")
    stats = get(client, "/api/statistics")
    assert dashboard["weekly_summary"] == stats["summary"]
    assert dashboard["weekly_summary"]["activity_count"] == 0
    assert dashboard["today_habits"] == dashboard["recent_activities"] == dashboard["active_goals"] == []
    assert dashboard["streak"]["current_days"] == 0
    assert len(dashboard["weekly_series"]) == len(stats["daily"]) == 7
    assert stats["by_activity_type"] == []
    assert all(day["activity_count"] == day["habit_completion_count"] == 0 for day in stats["daily"])
    assert stats["start_date"] == "2026-11-30" and stats["end_date"] == "2026-12-06"


def test_dashboard_selection_totals_and_shared_progress(api):
    client, db, _ = api
    seed(db)
    output = get(client, "/api/dashboard")
    assert output["date"] == "2026-12-02"
    summary = output["weekly_summary"]
    assert summary["activity_count"] == 3 and summary["duration_minutes"] == 50
    assert Decimal(summary["distance_km"]) == Decimal("6.75")
    assert summary["habit_completion_count"] == 2
    assert [habit["id"] for habit in output["today_habits"]] == [1, 2]
    assert [habit["is_completed"] for habit in output["today_habits"]] == [True, False]
    assert output["today_habits"][1]["weekdays"] == [3]
    assert [row["id"] for row in output["recent_activities"]] == [3, 2, 1, 5]
    assert output["recent_activities"][0]["activity_type_name"] == "Walking"
    assert {row["goal"]["id"] for row in output["active_goals"]} == {1, 6}
    for row in output["active_goals"]:
        goal = db.get(Goal, row["goal"]["id"])
        assert row["progress"] == calculate_progress(db, goal, TODAY).model_dump(mode="json")
        assert row["progress"]["is_completed"] is True
    assert output["streak"]["current_days"] == 4
    assert "user_id" not in str(output)
    assert all(day["activity_count"] == 0 for day in output["weekly_series"][3:])


def test_recent_limit_and_order_by_event_date_and_time(api):
    client, db, _ = api
    for id in range(1, 8):
        db.add(Activity(id=id, user_id=7, activity_type_id=1, activity_date=TODAY,
                        start_time=time(id, 0) if id < 7 else None))
    db.commit()
    recent = get(client, "/api/dashboard")["recent_activities"]
    assert [row["id"] for row in recent] == [6, 5, 4, 3, 2]


def test_statistics_metrics_filters_and_zero_days(api):
    client, db, _ = api
    seed(db)
    path = "/api/statistics?start_date=2026-11-29&end_date=2026-12-03"
    output = get(client, path)
    assert output["summary"]["activity_count"] == 4
    assert output["summary"]["duration_minutes"] == 60
    assert Decimal(output["summary"]["distance_km"]) == Decimal("7.75")
    assert output["summary"]["habit_completion_count"] == 2
    assert len(output["daily"]) == 5
    assert output["daily"][-1]["activity_count"] == output["daily"][-1]["habit_completion_count"] == 0
    assert [row["activity_type_name"] for row in output["by_activity_type"]] == ["Running", "Walking"]
    filtered = get(client, path + "&activity_type_id=1")
    assert filtered["summary"]["activity_count"] == 3
    assert filtered["summary"]["duration_minutes"] == 40
    assert filtered["summary"]["habit_completion_count"] == 2
    assert len(filtered["by_activity_type"]) == 1
    assert filtered["activity_type_id"] == 1
    for grouping in ("day", "week", "month"):
        series = get(client, path + "&group_by=" + grouping)["series"]
        assert sum(row["activity_count"] for row in series) == 4
        assert sum(row["habit_completion_count"] for row in series) == 2
    assert client.get(path + "&activity_type_id=3").status_code == 404
    assert client.get(path + "&activity_type_id=999").status_code == 404


@pytest.mark.parametrize("query", [
    "start_date=0&end_date=2026-12-02", "start_date=2026-02-30&end_date=2026-12-02",
    "start_date=2026-12-02", "end_date=2026-12-02",
    "start_date=2026-12-03&end_date=2026-12-01", "group_by=year",
    "start_date=2025-01-01&end_date=2026-01-02", "activity_type_id=0", "user_id=8",
])
def test_invalid_statistics_queries(api, query):
    assert api[0].get("/api/statistics?" + query).status_code == 422


def test_leap_year_and_future_intervals(api):
    client, db, _ = api
    seed(db)
    leap = get(client, "/api/statistics?start_date=2024-01-01&end_date=2024-12-31&group_by=month")
    assert len(leap["daily"]) == 366 and len(leap["series"]) == 12
    assert leap["series"][1]["period_end"] == "2024-02-29"
    future = get(client, "/api/statistics?start_date=2026-12-03&end_date=2026-12-04")
    assert future["summary"]["activity_count"] == future["summary"]["habit_completion_count"] == 0
    assert future["by_activity_type"] == []


def test_refresh_after_data_changes(api):
    client, db, _ = api
    seed(db)
    db.get(Activity, 3).duration_minutes = 40
    db.delete(db.scalar(select(HabitCompletion).where(HabitCompletion.habit_id == 1,
                                                    HabitCompletion.completion_date == TODAY)))
    db.get(Goal, 1).is_active = False
    db.commit()
    dashboard = get(client, "/api/dashboard")
    stats = get(client, "/api/statistics")
    assert dashboard["weekly_summary"] == stats["summary"]
    assert stats["summary"]["duration_minutes"] == 70
    assert dashboard["today_habits"][0]["is_completed"] is False
    assert [row["goal"]["id"] for row in dashboard["active_goals"]] == [6]


def test_no_cross_account_data_or_unauthenticated_access(api):
    client, db, app = api
    seed(db)
    app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(id=8)
    dashboard = get(client, "/api/dashboard")
    stats = get(client, "/api/statistics")
    assert [row["id"] for row in dashboard["recent_activities"]] == [4]
    assert [row["id"] for row in dashboard["today_habits"]] == [6]
    assert [row["goal"]["id"] for row in dashboard["active_goals"]] == [5]
    assert stats["summary"]["activity_count"] == 1
    assert stats["summary"]["duration_minutes"] == 999
    app.dependency_overrides.pop(get_current_user)
    for path in ("/api/dashboard", "/api/statistics"):
        assert client.get(path).status_code == 401


@pytest.mark.parametrize("grouping,dates,expected", [
    ("week", ["2026-12-31", "2027-01-01", "2027-01-04"], [("2026-12-31", "2027-01-01"), ("2027-01-04", "2027-01-04")]),
    ("month", ["2024-02-29", "2024-03-01"], [("2024-02-29", "2024-02-29"), ("2024-03-01", "2024-03-01")]),
    ("week", ["9999-12-31"], [("9999-12-31", "9999-12-31")]),
])
def test_calendar_bucket_boundaries(grouping, dates, expected):
    days = [DailyMetrics(date=date.fromisoformat(day), activity_count=1) for day in dates]
    buckets = grouped_metrics(days, grouping)
    assert [(str(row.period_start), str(row.period_end)) for row in buckets] == expected
    assert sum(row.activity_count for row in buckets) == len(dates)
