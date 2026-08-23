# -*- coding: utf-8 -*-
# type: ignore
from models.user.DatUser import DatUser
from modules.authentification.auth import hash_password


def seed_user(db):
    users = [
        DatUser(email="admin@example.com", password=hash_password("password")),
        DatUser(email="user@example.com", password=hash_password("password")),
    ]
    db.add_all(users)
