from datetime import datetime

from fastapi import APIRouter

router = APIRouter()


@router.get(
    "/health",
    summary="Health Check",
)
async def health():
    """
    Health endpoint.
    """

    return {
        "success": True,
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
    }