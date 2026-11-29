from types import SimpleNamespace
from unittest.mock import MagicMock

import httpx
import pytest

from app.services import google as google_service
from app.services import google_avatar
from app.services.avatar import MAX_AVATAR_BYTES, InvalidAvatarError
from app.services.google_avatar import download_picture, google_picture_url, import_google_avatar


GOOGLE_URL = "https://lh3.googleusercontent.com/a/abc123=s96-c"


def test_google_picture_is_requested_at_256_pixels():
    assert google_picture_url(GOOGLE_URL) == "https://lh3.googleusercontent.com/a/abc123=s256-c"


@pytest.mark.parametrize("value", [
    None,
    123,
    "",
    "http://lh3.googleusercontent.com/a/abc=s96-c",
    "https://evil.example.com/a.png",
    "https://googleusercontent.com.evil.example.com/a.png",
    "https://lh3.googleusercontent.com@evil.example.com/a.png",
    "https://127.0.0.1/a.png",
    "https://lh3.googleusercontent.com:8443/a/abc=s96-c",
    "https://lh3.googleusercontent.com/" + "a" * 2100,
])
def test_picture_urls_outside_google_are_rejected(value):
    assert google_picture_url(value) is None


def client_for(handler):
    return httpx.Client(transport=httpx.MockTransport(handler), follow_redirects=False)


def test_download_returns_the_image_bytes():
    with client_for(lambda request: httpx.Response(200, content=b"image-bytes")) as client:
        assert download_picture(GOOGLE_URL, client) == b"image-bytes"


def test_download_stops_above_the_size_limit():
    with client_for(lambda request: httpx.Response(200, content=b"\0" * (MAX_AVATAR_BYTES + 1))) as client:
        with pytest.raises(InvalidAvatarError):
            download_picture(GOOGLE_URL, client)


def test_download_does_not_follow_redirects():
    requests = []

    def handler(request):
        requests.append(str(request.url))
        return httpx.Response(302, headers={"location": "https://evil.example.com/a.png"})

    with client_for(handler) as client:
        with pytest.raises(httpx.HTTPError):
            download_picture(GOOGLE_URL, client)
    assert requests == [GOOGLE_URL]


@pytest.fixture
def flow(monkeypatch):
    calls = SimpleNamespace(downloads=[], replaced=[], error=None)

    def download(url, client=None):
        calls.downloads.append(url)
        if calls.error:
            raise calls.error
        return b"raw-image"

    monkeypatch.setattr(google_avatar, "download_picture", download)
    monkeypatch.setattr(google_avatar, "process_avatar", lambda data: b"webp:" + data)
    monkeypatch.setattr(google_avatar, "replace_avatar", lambda user, content, database: calls.replaced.append(content))
    return calls


def settings(r2_enabled=True):
    return SimpleNamespace(r2_enabled=r2_enabled)


def test_picture_is_processed_and_stored(flow):
    import_google_avatar(SimpleNamespace(avatar_key=None), GOOGLE_URL, MagicMock(), settings())
    assert flow.downloads == ["https://lh3.googleusercontent.com/a/abc123=s256-c"]
    assert flow.replaced == [b"webp:raw-image"]


@pytest.mark.parametrize("error", [httpx.ConnectTimeout("slow"), InvalidAvatarError("bad image")])
def test_a_failed_import_never_raises(flow, error):
    flow.error = error
    import_google_avatar(SimpleNamespace(avatar_key=None), GOOGLE_URL, MagicMock(), settings())
    assert flow.replaced == []


def test_existing_picture_is_not_replaced(flow):
    import_google_avatar(SimpleNamespace(avatar_key="avatars/1/own.webp"), GOOGLE_URL, MagicMock(), settings())
    assert flow.downloads == []


def test_nothing_is_downloaded_when_storage_is_disabled(flow):
    import_google_avatar(SimpleNamespace(avatar_key=None), GOOGLE_URL, MagicMock(), settings(r2_enabled=False))
    assert flow.downloads == []


def test_foreign_picture_url_is_never_downloaded(flow):
    import_google_avatar(SimpleNamespace(avatar_key=None), "https://evil.example.com/a.png", MagicMock(), settings())
    assert flow.downloads == []


def login_with(monkeypatch, existing_user):
    imported = []
    monkeypatch.setattr(google_service, "issue_session", lambda *args, **kwargs: None)
    monkeypatch.setattr(google_service, "import_google_avatar", lambda *args: imported.append(args))
    database = MagicMock()
    database.scalar.side_effect = [existing_user] if existing_user else [None, None]
    # the database fills these in when it flushes the new row
    database.add.side_effect = lambda user: (setattr(user, "id", 7), setattr(user, "is_active", True))
    config = SimpleNamespace(frontend_url="http://localhost:5173")
    claims = {"sub": "sub-1", "email": "ana@example.com", "email_verified": True, "name": "Ana", "picture": GOOGLE_URL}
    google_service.complete_google_login(claims, "/dashboard", MagicMock(), database, config)
    return imported


def test_new_google_account_gets_the_picture(monkeypatch):
    imported = login_with(monkeypatch, existing_user=None)
    assert len(imported) == 1
    assert imported[0][1] == GOOGLE_URL


def test_returning_google_account_is_left_alone(monkeypatch):
    existing = SimpleNamespace(id=1, is_active=True, email_verified=True, avatar_key=None)
    assert login_with(monkeypatch, existing_user=existing) == []
