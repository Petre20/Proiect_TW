from datetime import datetime, timezone
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from app.schemas.auth import UserOutput
from app.schemas.users import ProfileUpdate


def make_user(avatar_key):
    return SimpleNamespace(
        id=1, name="Ana", email="ana@example.com", role="user", is_active=True,
        email_verified=True, interests=[], created_at=datetime.now(timezone.utc),
        avatar_key=avatar_key,
    )


def test_name_is_trimmed():
    assert ProfileUpdate(name="  Ana  ").name == "Ana"


def test_name_keeps_diacritics():
    assert ProfileUpdate(name="Ștefan Țurcanu").name == "Ștefan Țurcanu"


@pytest.mark.parametrize("name", ["", "   ", "a" * 101])
def test_invalid_names_are_rejected(name):
    with pytest.raises(ValidationError):
        ProfileUpdate(name=name)


def test_avatar_url_is_built_from_the_key_version():
    output = UserOutput.model_validate(make_user("avatars/1/abc.webp"), from_attributes=True)
    assert output.avatar_url == "/api/users/me/avatar?v=abc"


def test_avatar_url_is_null_without_picture_and_key_is_not_exposed():
    output = UserOutput.model_validate(make_user(None), from_attributes=True)
    dumped = output.model_dump(mode="json")
    assert dumped["avatar_url"] is None
    assert "avatar_key" not in dumped
