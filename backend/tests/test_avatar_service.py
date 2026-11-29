from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from app.services import avatar
from app.services.storage import StorageError


@pytest.fixture
def storage(monkeypatch):
    uploads, deletes = [], []
    state = SimpleNamespace(upload_error=None, delete_error=None)

    def upload_file(key, content, content_type):
        if state.upload_error:
            raise state.upload_error
        uploads.append((key, content, content_type))
        return key

    def delete_file(key):
        deletes.append(key)
        if state.delete_error:
            raise state.delete_error

    monkeypatch.setattr(avatar, "upload_file", upload_file)
    monkeypatch.setattr(avatar, "delete_file", delete_file)
    return SimpleNamespace(uploads=uploads, deletes=deletes, state=state)


def make_user(key="avatars/1/old.webp"):
    return SimpleNamespace(id=1, avatar_key=key)


def test_replace_sets_new_key_commits_and_deletes_old(storage):
    user, database = make_user(), MagicMock()
    avatar.replace_avatar(user, b"webp-bytes", database)
    new_key = storage.uploads[0][0]
    assert storage.uploads == [(new_key, b"webp-bytes", "image/webp")]
    assert user.avatar_key == new_key != "avatars/1/old.webp"
    database.commit.assert_called_once()
    assert storage.deletes == ["avatars/1/old.webp"]


def test_replace_with_failed_upload_changes_nothing(storage):
    storage.state.upload_error = StorageError("down")
    user, database = make_user(), MagicMock()
    with pytest.raises(StorageError):
        avatar.replace_avatar(user, b"x", database)
    assert user.avatar_key == "avatars/1/old.webp"
    database.commit.assert_not_called()
    assert storage.deletes == []


def test_replace_succeeds_when_old_delete_fails(storage):
    storage.state.delete_error = StorageError("gone")
    user = make_user()
    avatar.replace_avatar(user, b"x", MagicMock())
    assert user.avatar_key == storage.uploads[0][0]


def test_replace_removes_new_object_when_commit_fails(storage):
    database = MagicMock()
    database.commit.side_effect = RuntimeError("db down")
    user = make_user()
    with pytest.raises(RuntimeError):
        avatar.replace_avatar(user, b"x", database)
    assert user.avatar_key == "avatars/1/old.webp"
    assert storage.deletes == [storage.uploads[0][0]]


def test_remove_clears_key_and_deletes_object(storage):
    user, database = make_user(), MagicMock()
    avatar.remove_avatar(user, database)
    assert user.avatar_key is None
    database.commit.assert_called_once()
    assert storage.deletes == ["avatars/1/old.webp"]


def test_remove_without_picture_is_a_noop(storage):
    database = MagicMock()
    avatar.remove_avatar(make_user(None), database)
    database.commit.assert_not_called()
    assert storage.deletes == []
