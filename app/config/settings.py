"""
Application configuration.

Uses pydantic-settings to load and validate environment variables at
startup. Any missing or malformed required variable will raise a
validation error immediately instead of surfacing as a runtime bug
later in the request lifecycle.
"""

from functools import lru_cache
from typing import Annotated, List

from pydantic import field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


class Settings(BaseSettings):
    """Strictly typed application settings, sourced from environment/.env."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # --- Application Metadata ---
    APP_NAME: str = "AI Document Assistant"
    APP_VERSION: str = "0.1.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    # --- API Configuration ---
    API_V1_PREFIX: str = "/api/v1"

    # --- CORS ---
    BACKEND_CORS_ORIGINS: Annotated[List[str], NoDecode] = [
        "http://localhost:5173",
        "http://localhost:3000",
    ]

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def split_cors_origins(cls, value: str | List[str]) -> List[str]:
        """Allow comma-separated strings from .env to become a list."""
        if isinstance(value, str):
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        return value

    # --- File Storage ---
    UPLOAD_DIR: str = "app/uploads"
    MAX_UPLOAD_SIZE_MB: int = 25

    # --- Vector Database (ChromaDB) ---
    CHROMA_PERSIST_DIR: str = "app/database/chroma_store"
    CHROMA_COLLECTION_NAME: str = "documents"

    # --- Embeddings (HuggingFace, local) ---
    EMBEDDING_MODEL_NAME: str = "sentence-transformers/all-MiniLM-L6-v2"

    # --- LLM (Ollama, local) ---
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL_NAME: str = "phi4"

    # --- Logging ---
    LOG_LEVEL: str = "INFO"


@lru_cache
def get_settings() -> Settings:
    """
    Return a cached Settings instance.

    Using lru_cache ensures the .env file is parsed and validated only
    once per process, and the same validated object is reused across
    every module that depends on configuration.
    """
    return Settings()


settings = get_settings()
