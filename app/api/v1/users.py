from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.schemas.user import UserOut
from app.services.user_export import write_user_list_file


router = APIRouter(prefix="/fastapiv1", tags=["users"])


@router.get("/users", response_model=List[UserOut])
async def read_users(db: Session = Depends(get_db)) -> List[UserOut]:
    """
    Return all users from the database.
    """
    try:
        users: List[User] = db.query(User).all()
        write_user_list_file(users)
        return users
    except Exception as exc:  # pylint: disable=broad-except
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch users list from database.",
        ) from exc


