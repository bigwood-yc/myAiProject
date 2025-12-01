import logging

from fastapi import FastAPI

from app.api.v1.users import router as users_router
from app.db.session import init_db, shutdown_db


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()


@app.on_event("startup")
def on_startup() -> None:
    """
    Initialize database and SSH tunnel on startup.
    """
    init_db()


@app.on_event("shutdown")
def on_shutdown() -> None:
    """
    Cleanly close database and SSH tunnel on shutdown.
    """
    shutdown_db()


app.include_router(users_router)


