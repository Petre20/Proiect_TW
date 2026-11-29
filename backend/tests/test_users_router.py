from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from app.config import get_settings
from app.dependencies import get_current_user
from app.main import app
from app.routers import users as users_router
from app.services.avatar import MAX_AVATAR_BYTES


TRUSTED = {"X-Requested-With": "WellTrack"}
UPLOAD = {"content": b"not-checked-here", "headers": {**TRUSTED, "Content-Type": "image/png"}}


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
    assert client.put("/api/users/me/avatar", **UPLOAD).status_code == 503


def test_get_avatar_without_picture_answers_404(client):
    sign_in(None)
    assert client.get("/api/users/me/avatar").status_code == 404


def test_get_avatar_with_r2_disabled_answers_503(client):
    sign_in("avatars/1/abc.webp")
    assert client.get("/api/users/me/avatar").status_code == 503


def test_upload_without_trusted_header_is_rejected(client):
    sign_in(None)
    assert client.put("/api/users/me/avatar", content=UPLOAD["content"]).status_code == 403


def test_body_over_the_limit_is_refused_before_processing(client, monkeypatch):
    sign_in(None)
    settings = get_settings().model_copy(update={"r2_enabled": True})
    app.dependency_overrides[get_settings] = lambda: settings
    response = client.put(
        "/api/users/me/avatar", content=b"\0" * (MAX_AVATAR_BYTES + 1),
        headers={**TRUSTED, "Content-Type": "image/png"},
    )
    assert response.status_code == 413


def test_declared_length_over_the_limit_is_refused_without_reading(client):
    sign_in(None)
    response = client.put(
        "/api/users/me/avatar", content=b"small",
        headers={**TRUSTED, "Content-Type": "image/png", "Content-Length": str(MAX_AVATAR_BYTES + 1)},
    )
    assert response.status_code == 413
