import re
from io import BytesIO

import pytest
from PIL import Image

from app.services.avatar import (
    MAX_AVATAR_BYTES,
    AvatarTooLargeError,
    InvalidAvatarError,
    avatar_version,
    new_avatar_key,
    process_avatar,
)


def encode(image: Image.Image, format: str, **options) -> bytes:
    buffer = BytesIO()
    image.save(buffer, format=format, **options)
    return buffer.getvalue()


def test_png_becomes_256_square_webp():
    result = process_avatar(encode(Image.new("RGB", (600, 300), "red"), "PNG"))
    with Image.open(BytesIO(result)) as image:
        assert image.format == "WEBP"
        assert image.size == (256, 256)


def test_output_has_no_exif():
    exif = Image.Exif()
    exif[0x010F] = "SomeCamera"
    source = encode(Image.new("RGB", (300, 300), "blue"), "JPEG", exif=exif)
    assert Image.open(BytesIO(source)).getexif()
    with Image.open(BytesIO(process_avatar(source))) as image:
        assert not image.getexif()


def test_rejects_text_renamed_as_image():
    with pytest.raises(InvalidAvatarError):
        process_avatar(b"not an image")


def test_rejects_gif():
    with pytest.raises(InvalidAvatarError):
        process_avatar(encode(Image.new("P", (50, 50)), "GIF"))


def test_rejects_over_five_megabytes():
    with pytest.raises(AvatarTooLargeError):
        process_avatar(b"\0" * (MAX_AVATAR_BYTES + 1))


def test_rejects_pixel_bomb():
    bomb = encode(Image.new("L", (6000, 6000)), "PNG")
    assert len(bomb) < MAX_AVATAR_BYTES
    with pytest.raises(InvalidAvatarError):
        process_avatar(bomb)


def test_key_and_version():
    key = new_avatar_key(7)
    assert re.fullmatch(r"avatars/7/[0-9a-f-]{36}\.webp", key)
    assert avatar_version(key) == key.split("/")[-1].removesuffix(".webp")
