from typing import Annotated

from fastapi import APIRouter, Depends, Response

from app.dependencies import DatabaseSession, get_current_user
from app.models import User
from app.schemas.dashboard import DashboardOutput
from app.services.dashboard import calculate_dashboard


router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])
CurrentUser = Annotated[User, Depends(get_current_user)]


@router.get("", response_model=DashboardOutput)
def get_dashboard(database: DatabaseSession, user: CurrentUser, response: Response) -> DashboardOutput:
    response.headers["Cache-Control"] = "no-store"
    return calculate_dashboard(database, user.id)
