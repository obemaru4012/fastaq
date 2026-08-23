# -*- coding: utf-8 -*-
# type: ignore
import re

from conftest import get_csrf_token


def get_responses(html: str) -> dict:
    import json

    match = re.search(r"data-responses='([^']*)'", html)
    return json.loads(match.group(1))


def test_login_page_shows_form(client):
    response = client.get("/login")

    assert response.status_code == 200
    assert 'id="root"' in response.text
    assert "csrf_token" in response.cookies


def test_login_requires_csrf_token(client, user):
    response = client.post(
        "/login", data={"email": user.email, "password": "secret123"}
    )

    assert response.status_code == 403


def test_login_wrong_password_shows_error_and_keeps_email(client, user):
    csrf_token = get_csrf_token(client)

    response = client.post(
        "/login",
        data={"email": user.email, "password": "wrongpass", "csrf_token": csrf_token},
    )

    assert response.status_code == 401
    responses = get_responses(response.text)
    assert responses["error"]
    assert responses["email"] == user.email


def test_login_success_sets_session_cookie_and_redirects(client, user):
    csrf_token = get_csrf_token(client)

    response = client.post(
        "/login",
        data={"email": user.email, "password": "secret123", "csrf_token": csrf_token},
        follow_redirects=False,
    )

    assert response.status_code == 303
    assert response.headers["location"] == "/"
    assert "session_id" in response.cookies


def test_login_page_redirects_when_already_authenticated(logged_in_client):
    response = logged_in_client.get("/login", follow_redirects=False)

    assert response.status_code == 303
    assert response.headers["location"] == "/"


def test_logout_clears_session(logged_in_client):
    response = logged_in_client.get("/logout", follow_redirects=False)

    assert response.status_code == 303
    assert response.headers["location"] == "/"

    # ログアウト後は保護ページに入れない
    response = logged_in_client.get("/samples", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers["location"] == "/login"
