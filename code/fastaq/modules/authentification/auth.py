# -*- coding: utf-8 -*-
# type: ignore
import secrets
from datetime import datetime, timedelta

import bcrypt
from fastapi import Depends, HTTPException, Request, Response, status
from sqlalchemy.orm import Session as DBSession

from config import settings
from database import Base, get_db


def _now() -> datetime:
    """DBの`DateTime`カラムはtz情報を保持しないため、比較・保存はnaiveなJST時刻に統一する。"""
    return datetime.now(Base.time_zone).replace(tzinfo=None)


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), hashed_password.encode("utf-8"))


class RedirectRequired(Exception):
    """未ログインをHTTPエラーではなくリダイレクトで表現するための例外。

    main.py側でapp.exception_handler(RedirectRequired)に登録し、
    RedirectResponse(url=exc.location)に変換する想定。
    """

    def __init__(self, location: str):
        self.location = location


class SessionAuth:
    """DBセッションベース認証(Flask-LoginのLoginManager相当)。

    session_modelにDatSession/DatUserSession/DatAdminSessionなど、
    `session_id`・`user_id`・`expiry`・`user`(relationship)を持つモデルを渡すことで、
    ユーザー種別ごとに独立した認証(Cookie名・セッションテーブルとも別)を扱える。
    """

    def __init__(
        self,
        session_model,
        cookie_name: str = "session_id",
        lifetime: timedelta = timedelta(days=14),
        login_url: str = "/login",
    ):
        self.session_model = session_model
        self.cookie_name = cookie_name
        self.lifetime = lifetime
        self.login_url = login_url

    def login_user(self, response: Response, db: DBSession, user) -> None:
        """認証成功後にセッションを発行し、Cookieにセットする(login_user相当)。"""
        token = secrets.token_urlsafe(32)
        db.add(self.session_model(session_id=token, user_id=user.id, expiry=_now() + self.lifetime))
        db.commit()
        response.set_cookie(
            self.cookie_name,
            token,
            httponly=True,
            secure=not settings.is_dev,
            samesite="lax",
            max_age=int(self.lifetime.total_seconds()),
        )

    def logout_user(self, request: Request, response: Response, db: DBSession) -> None:
        """セッションをDBから削除し、Cookieを破棄する(logout_user相当)。"""
        token = request.cookies.get(self.cookie_name)
        if token:
            db.query(self.session_model).filter(self.session_model.session_id == token).delete()
            db.commit()
        response.delete_cookie(self.cookie_name)

    def _get_session_user(self, request: Request, db: DBSession):
        token = request.cookies.get(self.cookie_name)
        if not token:
            return None

        session = db.query(self.session_model).filter(self.session_model.session_id == token).first()
        if session is None or session.expiry < _now():
            return None

        return session.user

    def get_current_user(self, request: Request, db: DBSession = Depends(get_db)):
        """未ログインなら401(login_required相当の依存関数)。"""
        user = self._get_session_user(request, db)
        if user is None:
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Not authenticated")
        return user

    def get_current_user_optional(self, request: Request, db: DBSession = Depends(get_db)):
        """未ログインならNone(current_user相当、ログイン任意ページ向け)。"""
        return self._get_session_user(request, db)

    def require_login(self, request: Request, db: DBSession = Depends(get_db)):
        """未ログインならlogin_urlへリダイレクト(Jinja2で描画するView用のlogin_required相当)。"""
        user = self._get_session_user(request, db)
        if user is None:
            raise RedirectRequired(self.login_url)
        return user
