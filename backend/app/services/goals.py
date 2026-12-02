from calendar import monthrange
from datetime import date, datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP
from zoneinfo import ZoneInfo

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Activity, Goal, Habit, HabitCompletion
from app.schemas.goals import GoalProgress


def current_date() -> date:
    return datetime.now(ZoneInfo("Europe/Bucharest")).date()


def goal_interval(goal: Goal, today: date) -> tuple[date, date]:
    # Un obiectiv viitor arata prima perioada; unul expirat arata ultima perioada.
    anchor = max(today, goal.start_date)
    if goal.end_date is not None:
        anchor = min(anchor, goal.end_date)
    if goal.period == "custom":
        return goal.start_date, goal.end_date
    if goal.period == "daily":
        start = end = anchor
    elif goal.period == "weekly":
        start = anchor - timedelta(days=anchor.weekday())
        end = start + timedelta(days=min(6, (date.max - start).days))
    else:
        start = anchor.replace(day=1)
        end = anchor.replace(day=monthrange(anchor.year, anchor.month)[1])
    return max(start, goal.start_date), min(end, goal.end_date or date.max)


def calculate_progress(database: Session, goal: Goal, today: date | None = None) -> GoalProgress:
    today = today if today is not None else current_date()
    start, end = goal_interval(goal, today)
    current = Decimal(0)
    if start <= today:
        if goal.habit_id is not None:
            statement = (
                select(func.count(HabitCompletion.id))
                .join(Habit, Habit.id == HabitCompletion.habit_id)
                .where(Habit.user_id == goal.user_id,
                       HabitCompletion.habit_id == goal.habit_id,
                       HabitCompletion.completion_date.between(start, min(end, today)))
            )
        else:
            metric = {
                "sessions": func.count(Activity.id),
                "minutes": func.coalesce(func.sum(Activity.duration_minutes), 0),
                "km": func.coalesce(func.sum(Activity.distance_km), 0),
            }[goal.target_unit]
            statement = select(metric).where(
                Activity.user_id == goal.user_id,
                Activity.activity_date.between(start, min(end, today)),
            )
            if goal.activity_type_id is not None:
                statement = statement.where(Activity.activity_type_id == goal.activity_type_id)
        current = Decimal(str(database.scalar(statement)))
    percent = (current * 100 / goal.target_value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return GoalProgress(
        goal_id=goal.id, period_start=start, period_end=end,
        current_value=current, target_value=goal.target_value,
        target_unit=goal.target_unit, progress_percent=percent,
        is_completed=current >= goal.target_value,
    )
