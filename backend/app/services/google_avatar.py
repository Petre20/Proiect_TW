import logging
import re
from urllib.parse import urlsplit

import httpx
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.config import Settings
from app.models import User
from app.services.avatar import (
    AVATAR_SIZE, MAX_AVATAR_BYTES, AvatarTooLargeError, InvalidAvatarError, process_avatar, replace_avatar,
)
from app.services.storage import StorageError


logger = logging.getLogger(__name__)

GOOGLE_PICTURE_HOST_SUFFIX = ".googleusercontent.com"
MAX_PICTURE_URL_LENGTH = 2048
PICTURE_TIMEOUT_SECONDS = 3


def google_picture_url(value: object) -> str | None:
    if not isinstance(value, str) or not value or len(value) > MAX_PICTURE_URL_LENGTH:
        return None
    try:
        parts = urlsplit(value)
        port = parts.port
    except ValueError:
        return None
    host = parts.hostname or ""
    if (
        parts.scheme != "https" or parts.username or parts.password
        or port not in (None, 443) or not host.endswith(GOOGLE_PICTURE_HOST_SUFFIX)
    ):
        return None
    return re.sub(r"=s\d+-c$", f"=s{AVATAR_SIZE}-c", value)


def download_picture(url: str, client: httpx.Client | None = None) -> bytes:
    owned = client is None
    client = client or httpx.Client(timeout=PICTURE_TIMEOUT_SECONDS, follow_redirects=False)
    try:
        with client.stream("GET", url) as response:
            response.raise_for_status()
            data = bytearray()
            for chunk in response.iter_bytes():
                data += chunk
                if len(data) > MAX_AVATAR_BYTES:
                    raise AvatarTooLargeError("The Google photo exceeds the allowed size.")
            return bytes(data)
    finally:
        if owned:
            client.close()


def import_google_avatar(user: User, picture: object, database: Session, settings: Settings) -> None:
    if user.avatar_key is not None or not settings.r2_enabled:
        return
    url = google_picture_url(picture)
    if url is None:
        return
    try:
        replace_avatar(user, process_avatar(download_picture(url)), database)
    except (httpx.HTTPError, InvalidAvatarError, StorageError, SQLAlchemyError):
        # Autentificarea nu depinde de poza; contul ramane fara imagine.
        logger.warning("The Google account photo could not be imported.")
