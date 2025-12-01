import json
import logging
from typing import List

from app.core.config import RESOURCES_DIR, USERLIST_PATH
from app.models.user import User
from app.schemas.user import UserOut


logger = logging.getLogger(__name__)


def write_user_list_file(users: List[User]) -> None:
    """
    Write the user list to a local file, one JSON string per line.
    """
    try:
        RESOURCES_DIR.mkdir(parents=True, exist_ok=True)
        user_dicts = [UserOut.model_validate(user).model_dump() for user in users]
        # Use default=str so datetime objects and other non-JSON-serializable
        # values are converted to strings (e.g. ISO format for datetime).
        lines = [json.dumps(item, ensure_ascii=False, default=str) for item in user_dicts]
        USERLIST_PATH.write_text("\n".join(lines), encoding="utf-8")
        logger.info("User list written to %s", USERLIST_PATH)
    except Exception as exc:  # pylint: disable=broad-except
        logger.exception("Failed to write user list file: %s", exc)


