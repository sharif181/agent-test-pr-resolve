"""Aggregates all route modules into a single router."""

from fastapi import APIRouter

from app.api.routes import health, index, version

api_router = APIRouter()
api_router.include_router(index.router)
api_router.include_router(health.router)
api_router.include_router(version.router)

