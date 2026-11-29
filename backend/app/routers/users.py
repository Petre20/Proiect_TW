from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, Response

from app.dependencies import AppSettings, DatabaseSession, get_current_user, require_trusted_request
from app.models import User
from app.schemas.auth import UserOutput
from app.schemas.users import ProfileUpdate
from app.services.avatar import (
    MAX_AVATAR_BYTES, AvatarTooLargeError, InvalidAvatarError,
    process_avatar, remove_avatar, replace_avatar,
)
from app.services.storage import StorageError, StorageFileNotFoundError, download_file


router = APIRouter(prefix="/api/users/me", tags=["Profil"])
trusted = [Depends(require_trusted_request)]
CurrentUser = Annotated[User, Depends(get_current_user)]
STORAGE_UNAVAILABLE = "Stocarea imaginilor nu este disponibila."
TOO_LARGE = "Imaginea trebuie sa aiba cel mult 5 MB."


async def read_avatar_body(request: Request) -> bytes:
    # Corpul brut este citit in flux si oprit la limita, fara a-l salva integral pe disc.
    declared = request.headers.get("content-length", "")
    if declared.isdigit() and int(declared) > MAX_AVATAR_BYTES:
        raise HTTPException(413, TOO_LARGE)
    body = bytearray()
    async for chunk in request.stream():
        body += chunk
        if len(body) > MAX_AVATAR_BYTES:
            raise HTTPException(413, TOO_LARGE)
    return bytes(body)


AvatarBody = Annotated[bytes, Depends(read_avatar_body)]


@router.patch("", response_model=UserOutput, dependencies=trusted)
def update_profile(payload: ProfileUpdate, response: Response, user: CurrentUser, database: DatabaseSession) -> User:
    user.name = payload.name
    database.commit()
    database.refresh(user)
    response.headers["Cache-Control"] = "no-store"
    return user


@router.put("/avatar", response_model=UserOutput, dependencies=trusted)
def upload_avatar(
    response: Response, user: CurrentUser, database: DatabaseSession, settings: AppSettings, body: AvatarBody,
) -> User:
    if not settings.r2_enabled:
        raise HTTPException(503, STORAGE_UNAVAILABLE)
    try:
        content = process_avatar(body)
    except AvatarTooLargeError:
        raise HTTPException(413, TOO_LARGE) from None
    except InvalidAvatarError:
        raise HTTPException(422, "Imaginea trebuie sa fie JPEG, PNG sau WebP, de cel mult 5 MB.") from None
    try:
        replace_avatar(user, content, database)
    except StorageError:
        raise HTTPException(503, STORAGE_UNAVAILABLE) from None
    database.refresh(user)
    response.headers["Cache-Control"] = "no-store"
    return user


@router.get("/avatar")
def get_avatar(user: CurrentUser, settings: AppSettings) -> Response:
    if user.avatar_key is None:
        raise HTTPException(404, "Nu exista poza de profil.")
    if not settings.r2_enabled:
        raise HTTPException(503, STORAGE_UNAVAILABLE)
    try:
        content = download_file(user.avatar_key)
    except StorageFileNotFoundError:
        raise HTTPException(404, "Nu exista poza de profil.") from None
    except StorageError:
        raise HTTPException(503, STORAGE_UNAVAILABLE) from None
    return Response(
        content, media_type="image/webp",
        headers={"Cache-Control": "private, max-age=31536000, immutable"},
    )


@router.delete("/avatar", status_code=204, dependencies=trusted)
def delete_avatar(user: CurrentUser, database: DatabaseSession) -> None:
    remove_avatar(user, database)
