import logging
from typing import Generator, Optional

from fastapi import HTTPException
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker
from sshtunnel import SSHTunnelForwarder

from app.core import config


logger = logging.getLogger(__name__)

Base = declarative_base()

ssh_tunnel: Optional[SSHTunnelForwarder] = None
engine = None
SessionLocal: Optional[sessionmaker] = None


def init_db() -> None:
    """
    Initialize SSH tunnel and database engine on startup, then ensure tables exist.
    """
    # Late import to avoid circular dependency at module import time.
    from app.models import user as user_model

    global ssh_tunnel, engine, SessionLocal  # pylint: disable=global-statement

    try:
        ssh_tunnel = SSHTunnelForwarder(
            (config.SSH_HOST, config.SSH_PORT),
            ssh_username=config.SSH_USERNAME,
            ssh_pkey=config.SSH_KEY_PATH,
            remote_bind_address=(config.DB_HOST, config.DB_PORT),
            local_bind_address=("127.0.0.1", 0),
        )
        ssh_tunnel.start()
        local_port: int = ssh_tunnel.local_bind_port

        database_url: str = config.build_database_url(local_port)
        engine = create_engine(database_url, echo=False, future=True)
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

        user_model.Base.metadata.create_all(bind=engine)
        logger.info("SSH tunnel established and database initialized.")
    except Exception as exc:  # pylint: disable=broad-except
        logger.exception("Error during SSH tunnel or database initialization: %s", exc)
        # We log and let the app start; endpoints will fail fast if DB is unavailable.


def shutdown_db() -> None:
    """
    Cleanly close DB resources and SSH tunnel on shutdown.
    """
    global ssh_tunnel, engine, SessionLocal  # pylint: disable=global-statement

    try:
        if engine is not None:
            engine.dispose()
        if ssh_tunnel is not None and ssh_tunnel.is_active:
            ssh_tunnel.stop()
    except Exception as exc:  # pylint: disable=broad-except
        logger.exception("Error during shutdown cleanup: %s", exc)


def get_db() -> Generator[Session, None, None]:
    """
    Yield a SQLAlchemy session bound to the MySQL connection via SSH tunnel.
    """
    if SessionLocal is None:
        logger.error("Database session factory is not initialized.")
        raise HTTPException(status_code=500, detail="Database is not initialized.")

    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()


