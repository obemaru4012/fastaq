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
from models.sample import DatSample
from modules.authentification.auth import SessionAuth
from modules.csrf.csrf import render_with_csrf, verify_csrf

BASE_DIR = Path(__file__).resolve().parents[2]

router = APIRouter(include_in_schema=False, dependencies=[Depends(verify_csrf)])
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

user_auth = SessionAuth(DatSession, cookie_name="session_id")


@router.api_route("/samples", methods=["GET"])
async def samples(request: Request,
                  db: DBSession = Depends(get_db),
                  current_user: DatUser = Depends(user_auth.get_current_user_optional)):
    if request.method == "GET":
        try:
            if current_user is None:
                return RedirectResponse(url="/login", status_code=303)

            samples = db.query(DatSample).filter(DatSample.deleted_at.is_(None)).all()
            responses = {
                "is_authenticated": current_user is not None,
                "samples": [
                    {
                        "id": sample.id,
                        "content": sample.content,
                        "created_at": str(sample.created_at),
                    }
                    for sample in samples
                ],
            }

            context = {
                "is_dev": settings.is_dev,
                "page_title": "サンプルデータ一覧",
                "responses": responses,
                "vite_dev_server": settings.vite_dev_server,
                "vite_entry": "pages/sample/samples/samples.jsx",
                "file_name": "assets/samples.js",
            }

            return render_with_csrf(templates, request, "index.html", context)

        except Exception as e:
            return {
                "status": "NG",
                "error": str(e),
                "traceback": traceback.format_exc(),
            }
