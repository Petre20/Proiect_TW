from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query, Response
from fastapi.exceptions import RequestValidationError
from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from app.dependencies import DatabaseSession, get_current_user, require_trusted_request
from app.models import ActivityType, Goal, Habit, User
from app.schemas.goals import GoalCreate, GoalOutput, GoalProgress, GoalUpdate
from app.services.goals import calculate_progress


router = APIRouter(prefix="/api/goals", tags=["Goals"])
CurrentUser = Annotated[User, Depends(get_current_user)]
GoalId = Annotated[int, Path(gt=0, le=9_223_372_036_854_775_807)]
trusted = [Depends(require_trusted_request)]
CONFIG_FIELDS = tuple(GoalCreate.model_fields)


def owned_goal(database, goal_id, user_id, *, lock=False) -> Goal:
    statement = select(Goal).where(Goal.id == goal_id, Goal.user_id == user_id)
    if lock:
        statement = statement.with_for_update()
    goal = database.scalar(statement)
    if goal is None:
        raise HTTPException(404, "Goal not found.")
    return goal


def validate_source(database, data: GoalCreate, user_id: int) -> None:
    # Blocam sursa pana la commit pentru a serializa crearea cu stergerea acesteia.
    for model, resource_id, message in (
        (ActivityType, data.activity_type_id, "Activity type not found."),
        (Habit, data.habit_id, "Habit not found."),
    ):
        if resource_id is not None:
            source = database.scalar(select(model).where(
                model.id == resource_id, model.user_id == user_id,
            ).with_for_update())
            if source is None:
                raise HTTPException(404, message)


def save_goal(database, goal: Goal) -> Goal:
    try:
        database.add(goal)
        database.commit()
    except SQLAlchemyError as error:
        database.rollback()
        if isinstance(error, IntegrityError) and getattr(error.orig, "sqlstate", None) == "23503":
            raise HTTPException(409, "The associated resource is no longer available.") from None
        raise
    database.refresh(goal)
    return goal


@router.post("", status_code=201, response_model=GoalOutput, dependencies=trusted)
def create_goal(data: GoalCreate, database: DatabaseSession, user: CurrentUser) -> Goal:
    validate_source(database, data, user.id)
    return save_goal(database, Goal(user_id=user.id, **data.model_dump()))


@router.get("", response_model=list[GoalOutput])
def list_goals(
    database: DatabaseSession, user: CurrentUser,
    is_active: Annotated[bool | None, Query()] = None,
) -> list[Goal]:
    statement = select(Goal).where(Goal.user_id == user.id)
    if is_active is not None:
        statement = statement.where(Goal.is_active.is_(is_active))
    return list(database.scalars(statement.order_by(Goal.created_at.desc(), Goal.id.desc())).all())


@router.get("/{goal_id}", response_model=GoalOutput)
def get_goal(goal_id: GoalId, database: DatabaseSession, user: CurrentUser) -> Goal:
    return owned_goal(database, goal_id, user.id)


@router.patch("/{goal_id}", response_model=GoalOutput, dependencies=trusted)
def update_goal(
    goal_id: GoalId, data: GoalUpdate, database: DatabaseSession, user: CurrentUser,
) -> Goal:
    goal = owned_goal(database, goal_id, user.id, lock=True)
    current = {field: getattr(goal, field) for field in CONFIG_FIELDS}
    try:
        validated = GoalCreate.model_validate({**current, **data.model_dump(exclude_unset=True)})
    except ValidationError as error:
        raise RequestValidationError([
            {**item, "loc": ("body", *item["loc"])}
            for item in error.errors(include_input=False, include_url=False)
        ]) from None
    validate_source(database, validated, user.id)
    for field, value in validated.model_dump().items():
        setattr(goal, field, value)
    return save_goal(database, goal)


@router.delete("/{goal_id}", status_code=204, response_class=Response, dependencies=trusted)
def delete_goal(goal_id: GoalId, database: DatabaseSession, user: CurrentUser) -> Response:
    goal = owned_goal(database, goal_id, user.id, lock=True)
    try:
        database.delete(goal)
        database.commit()
    except SQLAlchemyError:
        database.rollback()
        raise
    return Response(status_code=204)


@router.get("/{goal_id}/progress", response_model=GoalProgress)
def get_progress(goal_id: GoalId, database: DatabaseSession, user: CurrentUser) -> GoalProgress:
    return calculate_progress(database, owned_goal(database, goal_id, user.id))
