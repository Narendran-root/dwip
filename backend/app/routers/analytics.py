from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_db_session, require_roles
from app.models.user import UserRole
from app.schemas.analytics import DashboardMetrics, ForecastRead
from app.services.forecasting_service import ForecastingService

router = APIRouter(prefix="/analytics", tags=["analytics"])
authenticated_user = require_roles(UserRole.VIEWER, UserRole.ANALYST, UserRole.ADMIN)


@router.get("/dashboard", response_model=DashboardMetrics)
async def dashboard_metrics(
    session: Annotated[AsyncSession, Depends(get_db_session)],
    claims: Annotated[dict, Depends(authenticated_user)],
) -> DashboardMetrics:
    return await ForecastingService(session).dashboard_metrics()


@router.get("/forecast", response_model=ForecastRead)
async def forecast(
    claims: Annotated[dict, Depends(authenticated_user)],
    horizon_days: int = Query(default=7, ge=1, le=365),
) -> ForecastRead:
    return await ForecastingService().forecast_volume(horizon_days)
