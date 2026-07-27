from pydantic import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    ENV: str = "development"
    LOG_LEVEL: str = "INFO"
    WORKSPACE_ROOT: Optional[str] = None

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
