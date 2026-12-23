"""Info routes."""

from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter(tags=["info"])


@router.get("/info")
async def read_info() -> dict[str, str]:
    """Return application name and version."""
    settings = get_settings()
    return {"name": settings.app_name, "version": settings.app_version}
