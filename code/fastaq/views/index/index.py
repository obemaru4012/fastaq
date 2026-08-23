# -*- coding: utf-8 -*-
# type: ignore
import traceback
from pathlib import Path

from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session as DBSession

from config import settings
from database import get_db
from models.session.DatSession import DatSession
from modules.authentification.auth import SessionAuth
from modules.csrf.csrf import verify_csrf

BASE_DIR = Path(__file__).resolve().parents[2]

router = APIRouter(include_in_schema=False, dependencies=[Depends(verify_csrf)])
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

user_auth = SessionAuth(DatSession, cookie_name="session_id")


@router.get("/", include_in_schema=False)
async def index(request: Request, db: DBSession = Depends(get_db)):
    try:
        current_user = user_auth.get_current_user_optional(request, db)
        responses = {
            "message": "fastaq is running",
            "is_authenticated": current_user is not None,
        }
        context = {
            "is_dev": settings.is_dev,
            "page_title": "トップ",
            "responses": responses,
            "vite_dev_server": settings.vite_dev_server,
            "vite_entry": "pages/index/index.jsx",
            "file_name": "assets/index.js"
        }

        return templates.TemplateResponse(request, "index.html", context)
    except Exception as e:
        return {
            "status": "NG",
            "error": str(e),
            "traceback": traceback.format_exc(),
        }
