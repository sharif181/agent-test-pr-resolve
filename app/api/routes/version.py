"""Version routes."""

from fastapi import APIRouter


router = APIRouter(tags=["version"])


@router.get("/version")
async def get_version() -> dict[str, str]:
    """Return the application version."""
    return {"version": "0.1.0"}
