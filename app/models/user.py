from datetime import datetime
from typing import Optional

from sqlalchemy import CHAR, Column, DateTime, Integer, String

from app.db.session import Base


class User(Base):
    __tablename__ = "user"

    id: str = Column(CHAR(36), primary_key=True, index=True)
    name: Optional[str] = Column(String(128))
    signin: Optional[str] = Column(String(128))
    password: Optional[str] = Column(String(128))
    phone: Optional[str] = Column(String(64))
    icon: Optional[str] = Column(String(64))
    badge: Optional[str] = Column(String(64))
    hmaccount: Optional[str] = Column(String(128))
    limit: Optional[str] = Column(CHAR(32))
    status: Optional[int] = Column(Integer)
    pwd_expirytime: Optional[datetime] = Column(DateTime)
    updateopr: Optional[str] = Column(String(64))
    updatetime: Optional[datetime] = Column(DateTime)
    createtime: Optional[datetime] = Column(DateTime)


