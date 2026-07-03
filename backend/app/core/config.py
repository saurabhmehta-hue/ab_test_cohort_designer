"""
Application configuration.

All configurable values are loaded from environment variables when present,
otherwise sensible defaults are used.
"""

from functools import lru_cache
from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Global application settings."""

    APP_NAME: str = "AB Test Cohort Designer"
    APP_VERSION: str = "0.1.0"

    API_PREFIX: str = "/api/v1"

    HOST: str = "0.0.0.0"
    PORT: int = 8000

    DEBUG: bool = True

    LOG_LEVEL: str = "INFO"

    ALLOWED_ORIGINS: List[str] = Field(
        default_factory=lambda: [
            "http://localhost:3000",
            "http://localhost:5173",
        ]
    )

    UPLOAD_DIRECTORY: str = "app/uploads"
    REPORT_DIRECTORY: str = "app/reports"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()


settings = get_settings()