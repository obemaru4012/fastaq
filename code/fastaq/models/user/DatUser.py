# -*- coding: utf-8 -*-
# type: ignore
import datetime
from sqlalchemy import Column, BigInteger, Text, DateTime, text
from database import Base

class DatUser(Base):
    """ユーザーモデル"""

    __tablename__ = 'dat_users'
    __table_args__ = {
        'comment': 'ユーザーモデル'
    }

    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="ID")
    email = Column(Text(), name="email", nullable=False, comment="email")
    password = Column(Text(), name="password", comment="パスワード")
    created_at = Column(DateTime, nullable=False, default=lambda: datetime.datetime.now(Base.time_zone), server_default=text('CURRENT_TIMESTAMP'), comment="作成日")
    updated_at = Column(DateTime, nullable=False, default=lambda: datetime.datetime.now(Base.time_zone), server_default=text('CURRENT_TIMESTAMP'), onupdate=text('CURRENT_TIMESTAMP'), comment="更新日")
    deleted_at = Column(DateTime, nullable=True, comment="削除日時")

if __name__ == "__main__":
    pass
