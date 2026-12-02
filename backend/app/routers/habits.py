from datetime import datetime
from typing import Annotated
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Depends, HTTPException, Path, Query, Response
from fastapi.exceptions import RequestValidationError
from pydantic import ValidationError
from sqlalchemy import delete, func, select
from sqlalchemy.exc import SQLAlchemyError

from app.dependencies import DatabaseSession, get_current_user, require_trusted_request
from app.models import Habit, HabitCompletion, HabitSchedule, User
from app.schemas.common import ISODate
from app.schemas.habits import (
    HabitCompletionOutput, HabitCompletionQuery, HabitCreate, HabitOutput, HabitUpdate,
)


router = APIRouter(prefix="/api/habits", tags=["Habits"])

CurrentUser = Annotated[User, Depends(get_current_user)]


def _habit_output(habit: Habit, weekdays: list[int]) -> HabitOutput:
    return HabitOutput(
        id=habit.id,
        name=habit.name,
        frequency=habit.frequency,
        start_date=habit.start_date,
        is_active=habit.is_active,
        weekdays=sorted(weekdays),
        created_at=habit.created_at,
    )


def _load_weekdays(
    database: DatabaseSession,
    habit_ids: list[int],
) -> dict[int, list[int]]:
    if not habit_ids:
        return {}

    rows = database.execute(
        select(HabitSchedule.habit_id, HabitSchedule.weekday)
        .where(HabitSchedule.habit_id.in_(habit_ids))
        .order_by(HabitSchedule.habit_id, HabitSchedule.weekday)
    ).all()

    weekdays_by_habit: dict[int, list[int]] = {}
    for habit_id, weekday in rows:
        weekdays_by_habit.setdefault(habit_id, []).append(weekday)
    return weekdays_by_habit


@router.post(
    "",
    status_code=201,
    response_model=HabitOutput,
    dependencies=[Depends(require_trusted_request)],
)
def create_habit(
    data: HabitCreate,
    database: DatabaseSession,
    user: CurrentUser,
) -> HabitOutput:
    habit = Habit(
        user_id=user.id,
        **data.model_dump(exclude={"weekdays"}),
    )

    try:
        database.add(habit)
        # Obtinem ID-ul fara a confirma tranzactia inaintea programarii.
        database.flush()
        database.add_all([
            HabitSchedule(habit_id=habit.id, weekday=weekday)
            for weekday in data.weekdays
        ])
        database.commit()
    except SQLAlchemyError:
        database.rollback()
        raise

    database.refresh(habit)
    return _habit_output(habit, data.weekdays)


@router.get("", response_model=list[HabitOutput])
def list_habits(
    database: DatabaseSession,
    user: CurrentUser,
    is_active: Annotated[bool | None, Query()] = None,
) -> list[HabitOutput]:
    statement = select(Habit).where(Habit.user_id == user.id)
    if is_active is not None:
        statement = statement.where(Habit.is_active.is_(is_active))

    habits = list(database.scalars(
        statement.order_by(func.lower(Habit.name), Habit.id)
    ).all())
    habit_ids = [habit.id for habit in habits]
    # Incarcam programarea intr-o singura interogare pentru intreaga lista.
    weekdays_by_habit = _load_weekdays(database, habit_ids)

    today = datetime.now(ZoneInfo("Europe/Bucharest")).date()
    ticked_today = set(database.scalars(
        select(HabitCompletion.habit_id).where(
            HabitCompletion.habit_id.in_(habit_ids),
            HabitCompletion.completion_date == today,
        )
    ))

    def priority(habit: Habit) -> int:
        if not habit.is_active:
            return 3
        due = habit.start_date <= today and (
            habit.frequency == "daily"
            or today.isoweekday() in weekdays_by_habit.get(habit.id, [])
        )
        if not due:
            return 2
        return 1 if habit.id in ticked_today else 0

    # Sortarea este stabila, deci in fiecare grup ramane ordinea alfabetica.
    habits.sort(key=priority)
    return [
        _habit_output(habit, weekdays_by_habit.get(habit.id, []))
        for habit in habits
    ]


@router.get("/{habit_id}", response_model=HabitOutput)
def get_habit(
    habit_id: Annotated[int, Path(gt=0, le=9_223_372_036_854_775_807)],
    database: DatabaseSession,
    user: CurrentUser,
) -> HabitOutput:
    habit = database.scalar(
        select(Habit).where(Habit.id == habit_id, Habit.user_id == user.id)
    )
    if habit is None:
        raise HTTPException(404, "Habit not found.")

    weekdays_by_habit = _load_weekdays(database, [habit.id])
    return _habit_output(habit, weekdays_by_habit.get(habit.id, []))


@router.patch(
    "/{habit_id}",
    response_model=HabitOutput,
    dependencies=[Depends(require_trusted_request)],
)
def update_habit(
    habit_id: Annotated[int, Path(gt=0, le=9_223_372_036_854_775_807)],
    data: HabitUpdate,
    database: DatabaseSession,
    user: CurrentUser,
) -> HabitOutput:
    habit = database.scalar(
        select(Habit)
        .where(Habit.id == habit_id, Habit.user_id == user.id)
        .with_for_update()
    )
    if habit is None:
        raise HTTPException(404, "Habit not found.")

    current_weekdays = _load_weekdays(database, [habit.id]).get(habit.id, [])
    current = {
        "name": habit.name,
        "frequency": habit.frequency,
        "start_date": habit.start_date,
        "is_active": habit.is_active,
        "weekdays": current_weekdays,
    }
    changes = data.model_dump(exclude_unset=True)
    try:
        validated = HabitCreate.model_validate({**current, **changes})
    except ValidationError as error:
        # Combinatiile invalide frecventa/zile sunt erori ale cererii, nu erori 500.
        raise RequestValidationError([
            {**item, "loc": ("body", *item["loc"])}
            for item in error.errors(include_input=False, include_url=False)
        ]) from None

    try:
        for field_name, value in validated.model_dump(exclude={"weekdays"}).items():
            setattr(habit, field_name, value)

        if validated.weekdays != current_weekdays:
            database.execute(
                delete(HabitSchedule).where(HabitSchedule.habit_id == habit.id)
            )
            database.add_all([
                HabitSchedule(habit_id=habit.id, weekday=weekday)
                for weekday in validated.weekdays
            ])

        database.commit()
    except SQLAlchemyError:
        database.rollback()
        raise

    database.refresh(habit)
    return _habit_output(habit, validated.weekdays)


def _get_owned_habit(
    habit_id: int,
    database: DatabaseSession,
    user: User,
    *,
    lock: bool = False,
) -> Habit:
    statement = select(Habit).where(Habit.id == habit_id, Habit.user_id == user.id)
    if lock:
        statement = statement.with_for_update()
    habit = database.scalar(statement)
    if habit is None:
        raise HTTPException(404, "Habit not found.")
    return habit


@router.get("/{habit_id}/completions", response_model=list[HabitCompletionOutput])
def list_completions(
    habit_id: Annotated[int, Path(gt=0, le=9_223_372_036_854_775_807)],
    filters: Annotated[HabitCompletionQuery, Query()],
    database: DatabaseSession,
    user: CurrentUser,
) -> list[HabitCompletion]:
    _get_owned_habit(habit_id, database, user)
    statement = select(HabitCompletion).where(HabitCompletion.habit_id == habit_id)
    if filters.start_date is not None:
        statement = statement.where(HabitCompletion.completion_date >= filters.start_date)
    if filters.end_date is not None:
        statement = statement.where(HabitCompletion.completion_date <= filters.end_date)
    return list(database.scalars(statement.order_by(
        HabitCompletion.completion_date.desc(), HabitCompletion.id.desc(),
    )).all())


@router.put(
    "/{habit_id}/completions/{date}",
    status_code=201,
    response_model=HabitCompletionOutput,
    responses={200: {"model": HabitCompletionOutput, "description": "The completion already exists."}},
    dependencies=[Depends(require_trusted_request)],
)
def complete_habit(
    habit_id: Annotated[int, Path(gt=0, le=9_223_372_036_854_775_807)],
    completion_date: Annotated[ISODate, Path(alias="date")],
    response: Response,
    database: DatabaseSession,
    user: CurrentUser,
) -> HabitCompletion:
    # Acelasi lock ca la PATCH serializeaza bifarea cu schimbarile de program/stare.
    habit = _get_owned_habit(habit_id, database, user, lock=True)
    existing = database.scalar(select(HabitCompletion).where(
        HabitCompletion.habit_id == habit_id,
        HabitCompletion.completion_date == completion_date,
    ))
    if existing is not None:
        response.status_code = 200
        return existing

    if not habit.is_active:
        raise HTTPException(409, "The habit is inactive and does not accept new completions.")
    today = datetime.now(ZoneInfo("Europe/Bucharest")).date()
    if completion_date > today:
        raise HTTPException(422, "The completion date cannot be in the future.")
    if completion_date < habit.start_date:
        raise HTTPException(422, "The completion date is before the habit started.")
    if habit.frequency == "selected_days":
        scheduled = database.scalar(select(HabitSchedule.weekday).where(
            HabitSchedule.habit_id == habit_id,
            HabitSchedule.weekday == completion_date.isoweekday(),
        ))
        if scheduled is None:
            raise HTTPException(422, "The habit is not scheduled for this day.")

    completion = HabitCompletion(habit_id=habit_id, completion_date=completion_date)
    try:
        database.add(completion)
        database.commit()
    except SQLAlchemyError:
        database.rollback()
        raise
    database.refresh(completion)
    return completion


@router.delete(
    "/{habit_id}/completions/{date}",
    status_code=204,
    response_class=Response,
    dependencies=[Depends(require_trusted_request)],
)
def uncomplete_habit(
    habit_id: Annotated[int, Path(gt=0, le=9_223_372_036_854_775_807)],
    completion_date: Annotated[ISODate, Path(alias="date")],
    database: DatabaseSession,
    user: CurrentUser,
) -> Response:
    _get_owned_habit(habit_id, database, user, lock=True)
    try:
        database.execute(delete(HabitCompletion).where(
            HabitCompletion.habit_id == habit_id,
            HabitCompletion.completion_date == completion_date,
        ))
        database.commit()
    except SQLAlchemyError:
        database.rollback()
        raise
    return Response(status_code=204)
