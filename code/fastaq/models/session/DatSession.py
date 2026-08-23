# -*- coding: utf-8 -*-
# type: ignore
import datetime
from sqlalchemy import Column, BigInteger, String, DateTime, ForeignKey, text
from sqlalchemy.orm import relationship
from database import Base

class DatSession(Base):
    """セッションモデル"""

    __tablename__ = 'dat_sessions'
    __table_args__ = {
        'comment': 'セッションモデル'
    }

    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="ID")
    session_id = Column(String(255), unique=True, nullable=False, comment="セッショントークン")
    user_id = Column(BigInteger, ForeignKey("dat_users.id"), nullable=False, comment="ユーザーID")
    expiry = Column(DateTime, nullable=False, comment="有効期限")
    created_at = Column(DateTime, nullable=False, default=lambda: datetime.datetime.now(Base.time_zone), server_default=text('CURRENT_TIMESTAMP'), comment="作成日")

    user = relationship("DatUser")

if __name__ == "__main__":
    pass
