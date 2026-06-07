"""
EthicEye Configuration Module

Centralized application settings.

All configuration values are loaded from .env
and exposed through the Settings class.
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str
    DEBUG: bool

    POSTGRES_SERVER: str
    POSTGRES_PORT: int
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str

    DATASET_STORAGE_PATH: str
    MODEL_STORAGE_PATH: str
    VIDEO_STORAGE_PATH: str

    class Config:
        env_file = ".env"


settings = Settings()