"""Index routes."""

from fastapi import APIRouter

router = APIRouter(tags=["index"])


@router.get("/")
async def read_index() -> dict[str, str]:
    """Return a greeting confirming the service is up."""
    return {"message": "Hello AI World!"}
