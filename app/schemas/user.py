from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: Optional[str]
    signin: Optional[str]
    password: Optional[str]
    phone: Optional[str]
    icon: Optional[str]
    badge: Optional[str]
    hmaccount: Optional[str]
    limit: Optional[str]
    status: Optional[int]
    pwd_expirytime: Optional[datetime]
    updateopr: Optional[str]
    updatetime: Optional[datetime]
    createtime: Optional[datetime]


