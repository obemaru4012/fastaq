# -*- coding: utf-8 -*-
# type: ignore
from datetime import timedelta

import pytest
from fastapi import HTTPException

from database import Base
from models.session.DatSession import DatSession
from modules.authentification.auth import (
    RedirectRequired,
    SessionAuth,
    hash_password,
    verify_password,
)


def test_hash_password_is_not_plaintext():
    hashed = hash_password("secret123")

    assert hashed != "secret123"
    assert verify_password("secret123", hashed) is True
    assert verify_password("wrongpass", hashed) is False


class _FakeRequest:
    def __init__(self, cookies: dict):
        self.cookies = cookies


class _FakeResponse:
    def __init__(self):
        self.cookies = {}
        self.deleted = []

    def set_cookie(self, name, value, **kwargs):
        self.cookies[name] = value

    def delete_cookie(self, name):
        self.deleted.append(name)


def test_login_user_creates_session_row_and_cookie(db, user):
    auth = SessionAuth(DatSession, cookie_name="session_id")
    response = _FakeResponse()

    auth.login_user(response, db, user)

    assert "session_id" in response.cookies
    session = db.query(DatSession).filter(DatSession.user_id == user.id).first()
    assert session is not None
    assert session.session_id == response.cookies["session_id"]


def test_get_current_user_optional_returns_none_without_cookie(db):
    auth = SessionAuth(DatSession, cookie_name="session_id")
    request = _FakeRequest(cookies={})

    assert auth.get_current_user_optional(request, db) is None


def test_get_current_user_raises_401_without_cookie(db):
    auth = SessionAuth(DatSession, cookie_name="session_id")
    request = _FakeRequest(cookies={})

    with pytest.raises(HTTPException) as exc_info:
        auth.get_current_user(request, db)

    assert exc_info.value.status_code == 401


def test_require_login_raises_redirect_required_without_cookie(db):
    auth = SessionAuth(DatSession, cookie_name="session_id", login_url="/login")
    request = _FakeRequest(cookies={})

    with pytest.raises(RedirectRequired) as exc_info:
        auth.require_login(request, db)

    assert exc_info.value.location == "/login"


def test_expired_session_is_treated_as_logged_out(db, user):
    auth = SessionAuth(DatSession, cookie_name="session_id", lifetime=timedelta(days=1))
    response = _FakeResponse()
    auth.login_user(response, db, user)

    session = db.query(DatSession).filter(DatSession.user_id == user.id).first()
    session.expiry = session.expiry - timedelta(days=2)
    db.commit()

    request = _FakeRequest(cookies={"session_id": response.cookies["session_id"]})
    assert auth.get_current_user_optional(request, db) is None
