from typing import Annotated

from fastapi import APIRouter, Depends, Response

from app.dependencies import DatabaseSession, get_current_user
from app.models import User
from app.schemas.streaks import StreakOutput
from app.services.streaks import calculate_streaks


router = APIRouter(prefix="/api/streaks", tags=["Streaks"])
CurrentUser = Annotated[User, Depends(get_current_user)]


@router.get("", response_model=StreakOutput)
def get_streaks(database: DatabaseSession, user: CurrentUser, response: Response) -> StreakOutput:
    response.headers["Cache-Control"] = "no-store"
    return calculate_streaks(database, user.id)
