from datetime import date

from pydantic import BaseModel

from app.schemas.activities import ActivityOutput
from app.schemas.goals import GoalOutput, GoalProgress
from app.schemas.habits import HabitOutput
from app.schemas.statistics import DailyMetrics, Metrics
from app.schemas.streaks import StreakOutput


class RecentActivity(ActivityOutput):
    activity_type_name: str


class TodayHabit(HabitOutput):
    is_completed: bool


class DashboardGoal(BaseModel):
    goal: GoalOutput
    progress: GoalProgress


class DashboardOutput(BaseModel):
    date: date
    week_start: date
    week_end: date
    weekly_summary: Metrics
    weekly_series: list[DailyMetrics]
    streak: StreakOutput
    today_habits: list[TodayHabit]
    recent_activities: list[RecentActivity]
    active_goals: list[DashboardGoal]
