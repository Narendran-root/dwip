from fastapi import APIRouter

from app.core.config import get_settings
from app.schemas.health import HealthRead

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthRead)
async def health_check() -> HealthRead:
    settings = get_settings()
    return HealthRead(
        status="ok",
        service=settings.project_name,
        version=settings.api_version,
    )
