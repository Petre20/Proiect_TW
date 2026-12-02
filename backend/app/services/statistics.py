from datetime import date, datetime, timedelta
from decimal import Decimal
from zoneinfo import ZoneInfo

from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Activity, ActivityType, Habit, HabitCompletion
from app.schemas.statistics import (
    ActivityTypeMetrics, DailyMetrics, Grouping, Metrics, PeriodMetrics,
    StatisticsOutput, StatisticsQuery,
)


def current_date() -> date:
    return datetime.now(ZoneInfo("Europe/Bucharest")).date()


def week_bounds(today: date) -> tuple[date, date]:
    start = today - timedelta(days=today.weekday())
    return start, start + timedelta(days=min(6, (date.max - start).days))


def daily_metrics(
    database: Session, user_id: int, start: date, end: date, today: date,
    activity_type_id: int | None = None,
) -> list[DailyMetrics]:
    activity_query = select(
        Activity.activity_date, func.count(Activity.id),
        func.coalesce(func.sum(Activity.duration_minutes), 0),
        func.coalesce(func.sum(Activity.distance_km), 0),
    ).where(Activity.user_id == user_id, Activity.activity_date.between(start, min(end, today)))
    if activity_type_id is not None:
        activity_query = activity_query.where(Activity.activity_type_id == activity_type_id)
    activities = {
        row[0]: (row[1], row[2], row[3])
        for row in database.execute(activity_query.group_by(Activity.activity_date))
    }
    # Filtrul tipului afecteaza numai activitatile; bifarile sunt independente.
    completions = dict(database.execute(
        select(HabitCompletion.completion_date, func.count(HabitCompletion.id))
        .join(Habit, Habit.id == HabitCompletion.habit_id)
        .where(Habit.user_id == user_id,
               HabitCompletion.completion_date.between(start, min(end, today)))
        .group_by(HabitCompletion.completion_date)
    ).all())
    result = []
    for offset in range((end - start).days + 1):
        day = start + timedelta(days=offset)
        count, minutes, km = activities.get(day, (0, 0, Decimal("0.00")))
        result.append(DailyMetrics(
            date=day, activity_count=count, duration_minutes=minutes,
            distance_km=km, habit_completion_count=completions.get(day, 0),
        ))
    return result


def totals(days: list[DailyMetrics]) -> Metrics:
    return Metrics(
        activity_count=sum(day.activity_count for day in days),
        duration_minutes=sum(day.duration_minutes for day in days),
        distance_km=sum((day.distance_km for day in days), Decimal("0.00")),
        habit_completion_count=sum(day.habit_completion_count for day in days),
    )


def grouped_metrics(days: list[DailyMetrics], group_by: Grouping) -> list[PeriodMetrics]:
    buckets: dict[date, list[DailyMetrics]] = {}
    for day in days:
        if group_by == "week":
            key = day.date - timedelta(days=day.date.weekday())
        elif group_by == "month":
            key = day.date.replace(day=1)
        else:
            key = day.date
        buckets.setdefault(key, []).append(day)
    return [
        PeriodMetrics(period_start=group[0].date, period_end=group[-1].date,
                      **totals(group).model_dump())
        for group in buckets.values()
    ]


def calculate_statistics(
    database: Session, user_id: int, filters: StatisticsQuery, today: date | None = None,
) -> StatisticsOutput:
    today = today if today is not None else current_date()
    start, end = week_bounds(today) if filters.start_date is None else (filters.start_date, filters.end_date)
    type_id = filters.activity_type_id
    if type_id is not None and database.scalar(select(ActivityType.id).where(
        ActivityType.id == type_id, ActivityType.user_id == user_id,
    )) is None:
        raise HTTPException(404, "Activity type not found.")

    days = daily_metrics(database, user_id, start, end, today, type_id)
    breakdown = select(
        ActivityType.id, ActivityType.name, func.count(Activity.id),
        func.coalesce(func.sum(Activity.duration_minutes), 0),
        func.coalesce(func.sum(Activity.distance_km), 0),
    ).join(Activity, Activity.activity_type_id == ActivityType.id).where(
        ActivityType.user_id == user_id, Activity.user_id == user_id,
        Activity.activity_date.between(start, min(end, today)),
    )
    if type_id is not None:
        breakdown = breakdown.where(ActivityType.id == type_id)
    rows = database.execute(breakdown.group_by(ActivityType.id, ActivityType.name).order_by(
        func.coalesce(func.sum(Activity.duration_minutes), 0).desc(), ActivityType.id,
    ))
    return StatisticsOutput(
        start_date=start, end_date=end, group_by=filters.group_by, activity_type_id=type_id,
        summary=totals(days), series=grouped_metrics(days, filters.group_by), daily=days,
        by_activity_type=[ActivityTypeMetrics(
            activity_type_id=id, activity_type_name=name, activity_count=count,
            duration_minutes=minutes, distance_km=km,
        ) for id, name, count, minutes, km in rows],
    )
