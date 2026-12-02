from datetime import date

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.models import Activity, ActivityType, Goal, Habit, HabitCompletion, HabitSchedule
from app.schemas.activities import ActivityOutput
from app.schemas.dashboard import DashboardGoal, DashboardOutput, RecentActivity, TodayHabit
from app.schemas.goals import GoalOutput
from app.services.goals import calculate_progress
from app.services.statistics import current_date, daily_metrics, totals, week_bounds
from app.services.streaks import calculate_streaks


def calculate_dashboard(
    database: Session, user_id: int, today: date | None = None,
) -> DashboardOutput:
    today = today if today is not None else current_date()
    start, end = week_bounds(today)
    days = daily_metrics(database, user_id, start, end, today)
    scheduled_today = select(HabitSchedule.habit_id).where(
        HabitSchedule.habit_id == Habit.id, HabitSchedule.weekday == today.isoweekday(),
    ).exists()
    habits = database.scalars(select(Habit).where(
        Habit.user_id == user_id, Habit.is_active.is_(True), Habit.start_date <= today,
        or_(Habit.frequency == "daily", scheduled_today),
    ).order_by(func.lower(Habit.name), Habit.id)).all()
    habit_ids = [habit.id for habit in habits]
    weekdays: dict[int, list[int]] = {}
    completed: set[int] = set()
    if habit_ids:
        for habit_id, weekday in database.execute(select(HabitSchedule.habit_id, HabitSchedule.weekday).where(
            HabitSchedule.habit_id.in_(habit_ids),
        ).order_by(HabitSchedule.habit_id, HabitSchedule.weekday)):
            weekdays.setdefault(habit_id, []).append(weekday)
        completed = set(database.scalars(select(HabitCompletion.habit_id).where(
            HabitCompletion.habit_id.in_(habit_ids), HabitCompletion.completion_date == today,
        )))
    habit_outputs = [TodayHabit(
        id=habit.id, name=habit.name, frequency=habit.frequency, start_date=habit.start_date,
        is_active=habit.is_active, weekdays=weekdays.get(habit.id, []), created_at=habit.created_at,
        is_completed=habit.id in completed,
    ) for habit in habits]

    recent = database.execute(select(Activity, ActivityType.name).join(
        ActivityType, ActivityType.id == Activity.activity_type_id,
    ).where(Activity.user_id == user_id, ActivityType.user_id == user_id, Activity.activity_date <= today)
        .order_by(Activity.activity_date.desc(), Activity.start_time.desc().nulls_last(), Activity.id.desc())
        .limit(5)).all()
    goals = database.scalars(select(Goal).where(
        Goal.user_id == user_id, Goal.is_active.is_(True), Goal.start_date <= today,
        or_(Goal.end_date.is_(None), Goal.end_date >= today),
    ).order_by(Goal.created_at.desc(), Goal.id.desc())).all()
    return DashboardOutput(
        date=today, week_start=start, week_end=end,
        weekly_summary=totals(days), weekly_series=days,
        streak=calculate_streaks(database, user_id, today), today_habits=habit_outputs,
        recent_activities=[RecentActivity(
            **ActivityOutput.model_validate(activity).model_dump(), activity_type_name=name,
        ) for activity, name in recent],
        active_goals=[DashboardGoal(goal=GoalOutput.model_validate(goal),
                                   progress=calculate_progress(database, goal, today)) for goal in goals],
    )
