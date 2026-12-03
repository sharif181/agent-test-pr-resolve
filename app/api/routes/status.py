"""Status routes for the ops dashboard."""

from fastapi import APIRouter

router = APIRouter(tags=["status"])


@router.get("/status")
async def status_check() -> dict[str, str]:
    """Return service status."""
    return {"status": "ok"}