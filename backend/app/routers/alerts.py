from typing import Annotated

from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_db_session, require_roles
from app.models.user import UserRole
from app.schemas.alert import AlertCreate, AlertRead, AlertUpdate
from app.services.alert_service import AlertService

router = APIRouter(prefix="/alerts", tags=["alerts"])
analyst_or_admin = require_roles(UserRole.ANALYST, UserRole.ADMIN)
authenticated_user = require_roles(UserRole.VIEWER, UserRole.ANALYST, UserRole.ADMIN)


def get_alert_service(session: Annotated[AsyncSession, Depends(get_db_session)]) -> AlertService:
    return AlertService(session)


@router.post("", response_model=AlertRead, status_code=status.HTTP_201_CREATED)
async def create_alert(
    payload: AlertCreate,
    service: Annotated[AlertService, Depends(get_alert_service)],
    claims: Annotated[dict, Depends(analyst_or_admin)],
) -> AlertRead:
    return await service.create_alert(payload)


@router.get("", response_model=list[AlertRead])
async def list_alerts(
    service: Annotated[AlertService, Depends(get_alert_service)],
    claims: Annotated[dict, Depends(authenticated_user)],
    limit: Annotated[int, Query(ge=1, le=100)] = 25,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[AlertRead]:
    return await service.list_alerts(limit=limit, offset=offset)


@router.patch("/{alert_id}", response_model=AlertRead)
async def update_alert(
    alert_id: UUID,
    payload: AlertUpdate,
    service: Annotated[AlertService, Depends(get_alert_service)],
    claims: Annotated[dict, Depends(analyst_or_admin)],
) -> AlertRead:
    return await service.update_alert(alert_id, payload, actor_id=claims.get("sub"))
