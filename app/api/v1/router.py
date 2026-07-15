"""
Aggregates all v1 endpoint routers into a single APIRouter.

New endpoint modules (upload, chat, documents, etc.) get included here
in future episodes without touching main.py.
"""

from fastapi import APIRouter

from app.api.v1.endpoints import health

api_router = APIRouter()

api_router.include_router(health.router)
