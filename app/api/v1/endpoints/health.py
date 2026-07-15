"""Health / system-status endpoint."""

import logging

from fastapi import APIRouter

from app.config import settings
from app.schemas.health import HealthResponse

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Verify API health and loaded configuration",
    tags=["System"],
)
async def get_health() -> HealthResponse:
    """
    Lightweight verification checkpoint.

    Confirms the API process is up and that critical configuration
    (embedding model, LLM model, vector DB target) has loaded
    successfully from the environment.
    """
    logger.info("Health check requested.")

    return HealthResponse(
        status="ok",
        app_name=settings.APP_NAME,
        version=settings.APP_VERSION,
        environment=settings.ENVIRONMENT,
        embedding_model=settings.EMBEDDING_MODEL_NAME,
        llm_model=settings.OLLAMA_MODEL_NAME,
        vector_db="chromadb",
    )
