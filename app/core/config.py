"""
Database and SSH configuration for the FastAPI application.
"""

from pathlib import Path
from typing import Final


BASE_DIR: Final[Path] = Path(__file__).resolve().parents[2]

# SSH bastion configuration (sandbox)
SSH_HOST: Final[str] = "sandbox.hongmall.cloud"
SSH_PORT: Final[int] = 22
SSH_USERNAME: Final[str] = "ubuntu"
SSH_KEY_PATH: Final[str] = r"C:\Hongmall\sec\.sec\hongmall.sandbox.pem"

# Remote MySQL (RDS) configuration
DB_HOST: Final[str] = (
    "hmrds-sandbox-cluster.cluster-cpu2sog62aqe.us-east-1.rds.amazonaws.com"
)
DB_PORT: Final[int] = 52212
DB_USER: Final[str] = "admin"
DB_PASSWORD: Final[str] = "admin123"
DB_NAME: Final[str] = "wbauth"


def build_database_url(local_port: int) -> str:
    """
    Build the SQLAlchemy database URL for the given local SSH tunnel port.
    """
    return (
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
        f"@127.0.0.1:{local_port}/{DB_NAME}"
    )


RESOURCES_DIR: Final[Path] = BASE_DIR / "resources"
USERLIST_PATH: Final[Path] = RESOURCES_DIR / "userlist.txt"



