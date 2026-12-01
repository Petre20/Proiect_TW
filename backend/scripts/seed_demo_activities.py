"""Populate a local account with demo activities so the app has something to show."""
import argparse
from datetime import datetime, time, timedelta
from decimal import Decimal
from pathlib import Path
import random
import sys
from zoneinfo import ZoneInfo

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.database import get_engine
from app.models import Activity, ActivityType, User

TYPES = [
    "Running",
    "Cycling",
    "Swimming",
    "Yoga",
    "Gym",
    "Walking",
    "Reading",
    "Meditation",
]

# name: (weight, minutes, km range or None, intensities or None, start hours, notes)
PROFILES = {
    "Running": (5, (25, 65), (3.0, 12.0), ["light", "moderate", "hard"], (6, 19), [
        "Easy pace along the river.",
        "Felt strong on the last two kilometres.",
        "Legs were heavy, kept it short.",
        "Intervals on the track, 6 x 400m.",
        None,
    ]),
    "Cycling": (3, (40, 120), (15.0, 55.0), ["light", "moderate", "hard"], (7, 18), [
        "Windy but the hills were worth it.",
        "Coffee stop halfway.",
        None,
    ]),
    "Swimming": (2, (30, 55), (0.8, 2.0), ["moderate", "hard"], (7, 20), [
        "Worked on breathing every third stroke.",
        "Pool was empty, did extra laps.",
        None,
    ]),
    "Yoga": (3, (20, 60), None, ["light", "moderate"], (7, 21), [
        "Slow flow, hips finally loosened up.",
        "Evening stretch before bed.",
        None,
    ]),
    "Gym": (4, (45, 80), None, ["moderate", "hard"], (17, 20), [
        "Squat 5 x 5, felt smooth.",
        "Upper body day, bench is moving up.",
        "Deadlifts, grip gave out first.",
        None,
    ]),
    "Walking": (5, (20, 70), (1.5, 6.5), ["light", "moderate"], (8, 20), [
        "Lunch walk through the park.",
        "Long walk with a podcast.",
        None,
        None,
    ]),
    "Reading": (4, (15, 60), None, None, (21, 23), [
        "A chapter before sleep.",
        "Finished the book, the ending landed.",
        "Dense one, but worth slowing down for.",
        None,
    ]),
    "Meditation": (4, (5, 25), None, None, (6, 22), [
        "Mind was noisy, stayed with the breath.",
        "Ten quiet minutes before work.",
        None,
        None,
    ]),
}


def build_activities(user_id: int, type_ids: dict[str, int], days: int, seed: int) -> list[Activity]:
    rng = random.Random(seed)
    today = datetime.now(ZoneInfo("Europe/Bucharest")).date()
    names = list(PROFILES)
    weights = [PROFILES[name][0] for name in names]
    activities: list[Activity] = []

    for offset in range(days):
        day = today - timedelta(days=offset)
        # Today and the last few days are always active; older days have some rest.
        if offset > 4 and rng.random() < 0.22:
            continue

        count = 2 if rng.random() < 0.3 else 1
        for name in rng.sample(names, k=count) if offset > 4 else rng.choices(names, weights, k=count):
            _, minutes, km, intensities, hours, notes = PROFILES[name]
            start_hour = rng.randint(*hours)
            if day == today and start_hour > datetime.now(ZoneInfo("Europe/Bucharest")).hour:
                start_hour = max(0, datetime.now(ZoneInfo("Europe/Bucharest")).hour - 1)

            activities.append(
                Activity(
                    user_id=user_id,
                    activity_type_id=type_ids[name],
                    activity_date=day,
                    start_time=time(start_hour, rng.choice([0, 10, 15, 30, 45])),
                    duration_minutes=rng.randrange(minutes[0], minutes[1] + 1, 5),
                    distance_km=(
                        Decimal(f"{rng.uniform(*km):.2f}") if km else None
                    ),
                    intensity=rng.choice(intensities) if intensities else None,
                    notes=rng.choice(notes),
                )
            )

    return activities


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--email", help="Account to seed; defaults to the only user")
    parser.add_argument("--days", type=int, default=75)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument(
        "--reset",
        action="store_true",
        help="Delete the account's existing activities first",
    )
    args = parser.parse_args()

    with Session(get_engine()) as session:
        users = list(session.scalars(select(User).order_by(User.id)))
        if args.email:
            users = [user for user in users if user.email.lower() == args.email.lower()]
        if len(users) != 1:
            raise SystemExit("Pass --email: expected exactly one matching user.")
        user = users[0]

        existing = session.scalar(
            select(Activity.id).where(Activity.user_id == user.id).limit(1)
        )
        if existing is not None:
            if not args.reset:
                raise SystemExit("This account already has activities; use --reset to replace them.")
            session.execute(delete(Activity).where(Activity.user_id == user.id))

        type_ids = {
            row.name: row.id
            for row in session.scalars(
                select(ActivityType).where(ActivityType.user_id == user.id)
            )
        }
        for name in TYPES:
            if name not in type_ids:
                activity_type = ActivityType(user_id=user.id, name=name)
                session.add(activity_type)
                session.flush()
                type_ids[name] = activity_type.id

        activities = build_activities(user.id, type_ids, args.days, args.seed)
        session.add_all(activities)
        session.commit()
        print(f"Seeded {len(activities)} activities over {args.days} days for {user.email}.")


if __name__ == "__main__":
    main()
