import logging
from io import BytesIO
from uuid import uuid4

from PIL import Image, ImageOps, UnidentifiedImageError
from sqlalchemy.orm import Session

from app.models import User
from app.services.storage import StorageError, delete_file, upload_file


logger = logging.getLogger(__name__)

MAX_AVATAR_BYTES = 5 * 1024 * 1024
MAX_AVATAR_PIXELS = 25_000_000
AVATAR_SIZE = 256
ALLOWED_FORMATS = ["JPEG", "PNG", "WEBP"]


class InvalidAvatarError(Exception):
    pass


class AvatarTooLargeError(InvalidAvatarError):
    pass


def process_avatar(data: bytes) -> bytes:
    if len(data) > MAX_AVATAR_BYTES:
        raise AvatarTooLargeError("Imaginea depaseste dimensiunea permisa.")
    try:
        with Image.open(BytesIO(data), formats=ALLOWED_FORMATS) as image:
            width, height = image.size
            if width * height > MAX_AVATAR_PIXELS:
                raise InvalidAvatarError("Imaginea are prea multi pixeli.")
            image.load()
            image = ImageOps.exif_transpose(image)
            mode = "RGBA" if "A" in image.getbands() or "transparency" in image.info else "RGB"
            square = ImageOps.fit(image.convert(mode), (AVATAR_SIZE, AVATAR_SIZE))
    except InvalidAvatarError:
        raise
    except (UnidentifiedImageError, OSError, ValueError, SyntaxError, Image.DecompressionBombError):
        raise InvalidAvatarError("Fisierul nu este o imagine valida.") from None
    square.info.clear()
    output = BytesIO()
    square.save(output, format="WEBP", quality=85)
    return output.getvalue()


def new_avatar_key(user_id: int) -> str:
    return f"avatars/{user_id}/{uuid4()}.webp"


def avatar_version(key: str) -> str:
    return key.rsplit("/", 1)[-1].removesuffix(".webp")


def delete_quietly(key: str) -> None:
    try:
        delete_file(key)
    except StorageError:
        logger.warning("Obiectul %s nu a putut fi sters din R2.", key)


def replace_avatar(user: User, content: bytes, database: Session) -> None:
    old_key = user.avatar_key
    new_key = new_avatar_key(user.id)
    upload_file(new_key, content, "image/webp")
    user.avatar_key = new_key
    try:
        database.commit()
    except Exception:
        database.rollback()
        user.avatar_key = old_key
        delete_quietly(new_key)
        raise
    if old_key:
        delete_quietly(old_key)


def remove_avatar(user: User, database: Session) -> None:
    old_key = user.avatar_key
    if old_key is None:
        return
    user.avatar_key = None
    database.commit()
    delete_quietly(old_key)
