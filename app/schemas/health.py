"""Response schemas for the health/system-status endpoint."""

from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Structured payload returned by GET /api/v1/health."""

    status: str
    app_name: str
    version: str
    environment: str
    embedding_model: str
    llm_model: str
    vector_db: str
