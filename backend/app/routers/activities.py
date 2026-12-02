from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query, Response
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy import func, select

from app.dependencies import(
    DatabaseSession,
    get_current_user,
    require_trusted_request,
)

from app.schemas.activities import (
    ActivityCreate,
    ActivityOutput,
    ActivityUpdate,
    ActivityTypeCreate,
    ActivityTypeOutput,
    ActivityTypeUpdate,
    ActivityListOutput,
    ActivityListQuery,
)

from app.models import ActivityType, User, Activity, Goal

router = APIRouter(prefix="/api", tags=["Activities"])

CurrentUser = Annotated[User, Depends(get_current_user)]

@router.post(
    "/activity-types", 
    status_code=201, 
    response_model=ActivityTypeOutput, 
    dependencies=[Depends(require_trusted_request)],
)
def create_activity_type(
    data: ActivityTypeCreate,
    database: DatabaseSession,
    user: CurrentUser,
) -> ActivityType:
    activity_type = ActivityType(user_id=user.id, name=data.name)
    database.add(activity_type)

    try:
        database.commit()
    except IntegrityError as error:
        database.rollback()
        constraint_name = getattr(
            getattr(error.orig, "diag", None),
            "constraint_name",
            None,
        )

        if constraint_name == "uq_activity_types_user_name_lower":
            raise HTTPException(
                status_code=409,
                detail="An activity type with this name already exists.",
            ) from None

        raise

    database.refresh(activity_type)
    return activity_type

@router.get(
    "/activity-types",
    response_model=list[ActivityTypeOutput],
)
def list_activity_types(
    database: DatabaseSession,
    user: CurrentUser,
) -> list[ActivityType]:
    statement = (
        select(ActivityType)
        .where(ActivityType.user_id == user.id)
        .order_by(
            func.lower(ActivityType.name),
            ActivityType.id,
        )
    )

    return list(database.scalars(statement).all())

@router.patch(
    "/activity-types/{activity_type_id}",
    response_model=ActivityTypeOutput,
    dependencies=[Depends(require_trusted_request)],
)
def update_activity_type(
    activity_type_id: Annotated[int, Path(gt=0)],
    data: ActivityTypeUpdate,
    database: DatabaseSession,
    user: CurrentUser,
) -> ActivityType:
    activity_type = database.scalar(
        select(ActivityType).where(
            ActivityType.id == activity_type_id,
            ActivityType.user_id == user.id,
        )
    )

    if activity_type is None:
        raise HTTPException(
            status_code=404,
            detail="Activity type not found.",
        )

    activity_type.name = data.name

    try:
        database.commit()
    except IntegrityError as error:
        database.rollback()

        constraint_name = getattr(
            getattr(error.orig, "diag", None),
            "constraint_name",
            None,
        )

        if constraint_name == "uq_activity_types_user_name_lower":
            raise HTTPException(
                status_code=409,
                detail="An activity type with this name already exists.",
            ) from None

        raise

    database.refresh(activity_type)
    return activity_type

@router.post(
    "/activities",
    status_code=201,
    response_model=ActivityOutput,
    dependencies=[Depends(require_trusted_request)],
)
def create_activity(
    data: ActivityCreate,
    database: DatabaseSession,
    user: CurrentUser,
) -> Activity:
    activity_type = database.scalar(
        select(ActivityType).where(
            ActivityType.id == data.activity_type_id,
            ActivityType.user_id == user.id,
        )
    )

    if activity_type is None:
        raise HTTPException(
            status_code=404,
            detail="Activity type not found.",
        )

    activity = Activity(
        user_id=user.id,
        **data.model_dump(),
    )

    database.add(activity)

    try:
        database.commit()
    except IntegrityError as error:
        database.rollback()

        constraint_name = getattr(
            getattr(error.orig, "diag", None),
            "constraint_name",
            None,
        )

        if constraint_name == "fk_activities_type_owner":
            raise HTTPException(
                status_code=404,
                detail="The activity type is no longer available.",
            ) from None

        raise

    database.refresh(activity)
    return activity

@router.get(
    "/activities",
    response_model=ActivityListOutput,
)
def list_activities(
    filters: Annotated[ActivityListQuery, Query()],
    database: DatabaseSession,
    user: CurrentUser,
) -> dict[str, object]:
    conditions = [Activity.user_id == user.id]

    if filters.start_date is not None:
        conditions.append(
            Activity.activity_date >= filters.start_date
        )

    if filters.end_date is not None:
        conditions.append(
            Activity.activity_date <= filters.end_date
        )

    if filters.activity_type_id is not None:
        conditions.append(
            Activity.activity_type_id == filters.activity_type_id
        )

    total = database.scalar(
        select(func.count())
        .select_from(Activity)
        .where(*conditions)
    )

    statement = (
        select(Activity)
        .where(*conditions)
        .order_by(
            Activity.activity_date.desc(),
            Activity.id.desc(),
        )
        .offset((filters.page - 1) * filters.page_size)
        .limit(filters.page_size)
    )

    items = list(database.scalars(statement).all())

    return {
        "items": items,
        "total": total,
        "page": filters.page,
        "page_size": filters.page_size,
    }

@router.get(
    "/activities/{activity_id}",
    response_model=ActivityOutput,
)
def get_activity(
    activity_id: Annotated[
        int,
        Path(gt=0, le=9_223_372_036_854_775_807),
    ],
    database: DatabaseSession,
    user: CurrentUser,
) -> Activity:
    activity = database.scalar(
        select(Activity).where(
            Activity.id == activity_id,
            Activity.user_id == user.id,
        )
    )

    if activity is None:
        raise HTTPException(
            status_code=404,
            detail="Activity not found.",
        )

    return activity


@router.patch(
    "/activities/{activity_id}",
    response_model=ActivityOutput,
    dependencies=[Depends(require_trusted_request)],
)
def update_activity(
    activity_id: Annotated[
        int,
        Path(gt=0, le=9_223_372_036_854_775_807),
    ],
    data: ActivityUpdate,
    database: DatabaseSession,
    user: CurrentUser,
) -> Activity:
    activity = database.scalar(
        select(Activity)
        .where(
            Activity.id == activity_id,
            Activity.user_id == user.id,
        )
        .with_for_update()
    )

    if activity is None:
        raise HTTPException(404, "Activity not found.")

    changes = data.model_dump(exclude_unset=True)

    if "activity_type_id" in changes:
        activity_type = database.scalar(
            select(ActivityType).where(
                ActivityType.id == changes["activity_type_id"],
                ActivityType.user_id == user.id,
            )
        )
        if activity_type is None:
            raise HTTPException(404, "Activity type not found.")

    for field_name, value in changes.items():
        setattr(activity, field_name, value)

    try:
        database.commit()
    except IntegrityError as error:
        database.rollback()
        constraint_name = getattr(
            getattr(error.orig, "diag", None),
            "constraint_name",
            None,
        )
        if constraint_name == "fk_activities_type_owner":
            raise HTTPException(
                404, "The activity type is no longer available."
            ) from None
        raise

    database.refresh(activity)
    return activity


@router.delete(
    "/activities/{activity_id}",
    status_code=204,
    response_class=Response,
    dependencies=[Depends(require_trusted_request)],
)
def delete_activity(
    activity_id: Annotated[
        int,
        Path(gt=0, le=9_223_372_036_854_775_807),
    ],
    database: DatabaseSession,
    user: CurrentUser,
) -> Response:
    activity = database.scalar(
        select(Activity)
        .where(
            Activity.id == activity_id,
            Activity.user_id == user.id,
        )
        .with_for_update()
    )

    if activity is None:
        raise HTTPException(404, "Activity not found.")

    try:
        database.delete(activity)
        database.commit()
    except SQLAlchemyError:
        database.rollback()
        raise

    return Response(status_code=204)


@router.delete(
    "/activity-types/{activity_type_id}",
    status_code=204,
    response_class=Response,
    dependencies=[Depends(require_trusted_request)],
)
def delete_activity_type(
    activity_type_id: Annotated[
        int,
        Path(gt=0, le=9_223_372_036_854_775_807),
    ],
    database: DatabaseSession,
    user: CurrentUser,
) -> Response:
    activity_type = database.scalar(
        select(ActivityType)
        .where(
            ActivityType.id == activity_type_id,
            ActivityType.user_id == user.id,
        )
        .with_for_update()
    )

    if activity_type is None:
        raise HTTPException(404, "Activity type not found.")

    used_by_activity = database.scalar(
        select(Activity.id)
        .where(
            Activity.activity_type_id == activity_type_id,
            Activity.user_id == user.id,
        )
        .limit(1)
    )

    used_by_goal = database.scalar(
        select(Goal.id)
        .where(Goal.activity_type_id == activity_type_id, Goal.user_id == user.id)
        .limit(1)
    )

    if used_by_activity is not None or used_by_goal is not None:
        raise HTTPException(
            409, "The activity type is in use and cannot be deleted."
        )

    try:
        database.delete(activity_type)
        database.commit()
    except SQLAlchemyError as error:
        database.rollback()
        # PostgreSQL 23503: o referinta existenta impiedica stergerea.
        if (
            isinstance(error, IntegrityError)
            and getattr(error.orig, "sqlstate", None) == "23503"
        ):
            raise HTTPException(
                409, "The activity type is in use and cannot be deleted."
            ) from None
        raise

    return Response(status_code=204)
