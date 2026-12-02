from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response

from app.dependencies import DatabaseSession, get_current_user
from app.models import User
from app.schemas.statistics import StatisticsOutput, StatisticsQuery
from app.services.statistics import calculate_statistics


router = APIRouter(prefix="/api/statistics", tags=["Statistics"])
CurrentUser = Annotated[User, Depends(get_current_user)]


@router.get("", response_model=StatisticsOutput)
def get_statistics(
    filters: Annotated[StatisticsQuery, Query()], database: DatabaseSession,
    user: CurrentUser, response: Response,
) -> StatisticsOutput:
    response.headers["Cache-Control"] = "no-store"
    return calculate_statistics(database, user.id, filters)
