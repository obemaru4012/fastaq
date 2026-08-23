# type: ignore
from zoneinfo import ZoneInfo

from sqlalchemy import create_engine
from sqlalchemy.orm import as_declarative, sessionmaker

from config import settings

engine = create_engine(settings.database_url, pool_pre_ping=True, pool_recycle=280)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@as_declarative()
class Base:
    """SQLAlchemyModel用基底クラス
    """

    time_zone = ZoneInfo(settings.tz)