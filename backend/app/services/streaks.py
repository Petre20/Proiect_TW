from collections.abc import Iterable
from datetime import date, datetime
from zoneinfo import ZoneInfo

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Activity, Habit, HabitCompletion
from app.schemas.streaks import StreakOutput


def current_date() -> date:
    return datetime.now(ZoneInfo("Europe/Bucharest")).date()


def streaks_from_dates(active_days: Iterable[date], today: date) -> StreakOutput:
    # O zi contribuie o singura data, indiferent de numarul sau sursa realizarilor.
    days = sorted({day for day in active_days if day <= today})
    run = longest = 0
    previous = None
    for day in days:
        run = run + 1 if previous is not None and (day - previous).days == 1 else 1
        longest = max(longest, run)
        previous = day

    # Astazi poate fi inca necompletata; o serie terminata ieri ramane curenta.
    current = run if previous is not None and (today - previous).days <= 1 else 0
    return StreakOutput(current_days=current, longest_days=longest, as_of_date=today)


def calculate_streaks(
    database: Session, user_id: int, today: date | None = None,
) -> StreakOutput:
    today = today if today is not None else current_date()
    activity_days = select(Activity.activity_date.label("active_date")).where(
        Activity.user_id == user_id, Activity.activity_date <= today,
    )
    completion_days = (
        select(HabitCompletion.completion_date.label("active_date"))
        .join(Habit, Habit.id == HabitCompletion.habit_id)
        .where(Habit.user_id == user_id, HabitCompletion.completion_date <= today)
    )
    # UNION combina sursele si elimina duplicatele in aceeasi interogare.
    # Istoricul obiceiurilor inactive ramane eligibil, chiar dupa schimbarea programarii.
    days = database.scalars(activity_days.union(completion_days)).all()
    return streaks_from_dates(days, today)
