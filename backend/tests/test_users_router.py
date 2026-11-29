from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from app.config import get_settings
from app.dependencies import get_current_user
from app.main import app
from app.routers import users as users_router


TRUSTED = {"X-Requested-With": "WellTrack"}
UPLOAD = {"file": ("avatar.png", b"not-checked-here", "image/png")}


@pytest.fixture
def client(monkeypatch):
    def storage_must_not_be_used(*args, **kwargs):
        raise AssertionError("Testul nu trebuie sa acceseze R2.")

    monkeypatch.setattr(users_router, "download_file", storage_must_not_be_used)
    monkeypatch.setattr(users_router, "replace_avatar", storage_must_not_be_used)
    settings = get_settings().model_copy(update={"r2_enabled": False})
    app.dependency_overrides[get_settings] = lambda: settings
    yield TestClient(app)
    app.dependency_overrides.clear()


def sign_in(avatar_key):
    app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(id=1, avatar_key=avatar_key)


def test_upload_with_r2_disabled_answers_503(client):
    sign_in(None)
    assert client.put("/api/users/me/avatar", files=UPLOAD, headers=TRUSTED).status_code == 503


def test_get_avatar_without_picture_answers_404(client):
    sign_in(None)
    assert client.get("/api/users/me/avatar").status_code == 404


def test_get_avatar_with_r2_disabled_answers_503(client):
    sign_in("avatars/1/abc.webp")
    assert client.get("/api/users/me/avatar").status_code == 503


def test_upload_without_trusted_header_is_rejected(client):
    sign_in(None)
    assert client.put("/api/users/me/avatar", files=UPLOAD).status_code == 403
