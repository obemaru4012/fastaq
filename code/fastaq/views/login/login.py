# -*- coding: utf-8 -*-
# type: ignore
import traceback
from pathlib import Path

from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session as DBSession

from config import settings
from database import get_db
from models.session import DatSession
from models.user import DatUser
from modules.authentification.auth import SessionAuth, verify_password
from modules.csrf.csrf import render_with_csrf, verify_csrf

BASE_DIR = Path(__file__).resolve().parents[2]

router = APIRouter(include_in_schema=False, dependencies=[Depends(verify_csrf)])
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

user_auth = SessionAuth(DatSession, cookie_name="session_id")


@router.api_route("/login", methods=["GET", "POST"])
async def login(request: Request, 
                db: DBSession = Depends(get_db), 
                current_user: DatUser = Depends(user_auth.get_current_user_optional),):
    context = {
        "is_dev": settings.is_dev,
        "page_title": "ログイン",
        "vite_dev_server": settings.vite_dev_server,
        "vite_entry": "pages/login/login.jsx",
        "file_name": "assets/login.js",
    }

    if request.method == "GET":
        try:
            if current_user is not None:
                return RedirectResponse(url="/", status_code=303)

            return render_with_csrf(templates, request, "index.html", {**context, "responses": {}})

        except Exception as e:
            return {
                "status": "NG",
                "error": str(e),
                "traceback": traceback.format_exc(),
            }

    if request.method == "POST":
        try:
            form = await request.form()
            email = form.get("email", "")
            password = form.get("password", "")

            user = db.query(DatUser).filter(DatUser.email == email).first()

            if user is not None and verify_password(password, user.password):
                response = RedirectResponse(url="/", status_code=303)
                user_auth.login_user(response, db, user)
                return response

            return render_with_csrf(
                templates,
                request,
                "index.html",
                {
                    **context,
                    "responses": {
                        "error": "メールアドレスまたはパスワードが違います",
                        "email": email,
                    },
                },
                status_code=401,
            )

        except Exception as e:
            return {
                "status": "NG",
                "error": str(e),
                "traceback": traceback.format_exc(),
            }

@router.api_route("/logout", methods=["GET"])
async def logout(request: Request,
                db: DBSession = Depends(get_db),
                current_user: DatUser = Depends(user_auth.get_current_user)):
    if request.method == "GET":
        try:
            if current_user is None:
                return RedirectResponse(url="/login", status_code=303)

            response = RedirectResponse(url="/", status_code=303)
            user_auth.logout_user(request, response, db)

            return response

        except Exception as e:
            return {
                "status": "NG",
                "error": str(e),
                "traceback": traceback.format_exc(),
            }