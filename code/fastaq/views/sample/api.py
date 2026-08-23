# -*- coding: utf-8 -*-
# type: ignore
import datetime
import traceback

from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session as DBSession

from database import Base, get_db
from models.session import DatSession
from models.user import DatUser
from models.sample import DatSample
from modules.authentification.auth import SessionAuth
from modules.csrf.csrf import verify_csrf

router = APIRouter(tags=["samples"], dependencies=[Depends(verify_csrf)])

user_auth = SessionAuth(DatSession, cookie_name="session_id")


@router.post("/samples/store")
async def store(request: Request,
                db: DBSession = Depends(get_db),
                current_user: DatUser = Depends(user_auth.get_current_user)):
    try:
        body = await request.json()
        content = body.get("content", "")

        sample = DatSample(content=content)
        db.add(sample)
        db.commit()
        db.refresh(sample)

        return {
            "status": "ok",
            "sample": {
                "id": sample.id,
                "content": sample.content,
                "created_at": str(sample.created_at),
            },
        }

    except Exception as e:
        return {
            "status": "NG",
            "error": str(e),
            "traceback": traceback.format_exc(),
        }


@router.post("/samples/{sample_id}/update")
async def update(request: Request,
                sample_id: int,
                db: DBSession = Depends(get_db),
                current_user: DatUser = Depends(user_auth.get_current_user)):
    try:
        body = await request.json()
        content = body.get("content", "")

        sample = db.query(DatSample).filter(DatSample.id == sample_id).first()
        if sample is None:
            return {"status": "NG", "error": "sample not found"}

        sample.content = content
        db.commit()

        return {
            "status": "ok",
            "sample": {
                "id": sample.id,
                "content": sample.content,
                "created_at": str(sample.created_at),
            },
        }

    except Exception as e:
        return {
            "status": "NG",
            "error": str(e),
            "traceback": traceback.format_exc(),
        }


@router.post("/samples/{sample_id}/delete")
async def delete(request: Request,
                sample_id: int,
                db: DBSession = Depends(get_db),
                current_user: DatUser = Depends(user_auth.get_current_user)):
    try:
        sample = db.query(DatSample).filter(DatSample.id == sample_id).first()
        if sample is not None:
            sample.deleted_at = datetime.datetime.now(Base.time_zone)
            db.commit()

        return {"status": "ok"}

    except Exception as e:
        return {
            "status": "NG",
            "error": str(e),
            "traceback": traceback.format_exc(),
        }
