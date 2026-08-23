# -*- coding: utf-8 -*-
# type: ignore
from database import SessionLocal
from seeders.seed_user import seed_user


def run():
    db = SessionLocal()
    try:
        seed_user(db)
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    run()
