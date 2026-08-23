# -*- coding: utf-8 -*-
# type: ignore
import os

os.environ.setdefault("APP_ENV", "local")

import pytest
from sqlalchemy import Integer, create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

from database import Base, get_db
from models.user.DatUser import DatUser
from models.session.DatSession import DatSession
from models.sample.DatSample import DatSample
from modules.authentification.auth import hash_password

# SQLiteはBIGINT主キーをROWIDエイリアスとして自動採番しない仕様のため、
# テスト用にだけ型をIntegerへ差し替える(本番のMySQLではBIGINT AUTO_INCREMENTのまま問題ない)。
for model in (DatUser, DatSession, DatSample):
    model.__table__.columns["id"].type = Integer()


@pytest.fixture()
def engine():
    return create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )


@pytest.fixture()
def session_factory(engine):
    Base.metadata.create_all(engine)
    yield sessionmaker(bind=engine)
    Base.metadata.drop_all(engine)


@pytest.fixture()
def db(session_factory):
    session = session_factory()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def client(session_factory):
    import main

    def override_get_db():
        session = session_factory()
        try:
            yield session
        finally:
            session.close()

    main.app.dependency_overrides[get_db] = override_get_db
    with TestClient(main.app) as test_client:
        yield test_client
    main.app.dependency_overrides.clear()


@pytest.fixture()
def user(db):
    user = DatUser(email="a@example.com", password=hash_password("secret123"))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_csrf_token(client, path="/login"):
    response = client.get(path)
    return response.cookies.get("csrf_token")


@pytest.fixture()
def logged_in_client(client, user):
    csrf_token = get_csrf_token(client)
    client.post(
        "/login",
        data={"email": user.email, "password": "secret123", "csrf_token": csrf_token},
    )
    return client
