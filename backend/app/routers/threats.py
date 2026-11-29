from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_db_session, require_roles
from app.models.user import UserRole
from app.models.threat import ThreatSeverity, ThreatStatus
from app.schemas.threat import ThreatCreate, ThreatList, ThreatRead, ThreatUpdate
from app.services.threat_service import ThreatService

router = APIRouter(prefix="/threats", tags=["threats"])
analyst_or_admin = require_roles(UserRole.ANALYST, UserRole.ADMIN)
admin_only = require_roles(UserRole.ADMIN)
authenticated_user = require_roles(UserRole.VIEWER, UserRole.ANALYST, UserRole.ADMIN)


def get_threat_service(
    session: Annotated[AsyncSession, Depends(get_db_session)],
) -> ThreatService:
    return ThreatService(session)


@router.post("", response_model=ThreatRead, status_code=status.HTTP_201_CREATED)
async def create_threat(
    payload: ThreatCreate,
    service: Annotated[ThreatService, Depends(get_threat_service)],
    claims: Annotated[dict, Depends(analyst_or_admin)],
) -> ThreatRead:
    return await service.create_threat(payload)


@router.get("", response_model=ThreatList)
async def list_threats(
    service: Annotated[ThreatService, Depends(get_threat_service)],
    claims: Annotated[dict, Depends(authenticated_user)],
    limit: Annotated[int, Query(ge=1, le=100)] = 25,
    offset: Annotated[int, Query(ge=0)] = 0,
    severity: ThreatSeverity | None = None,
    status_filter: ThreatStatus | None = Query(default=None, alias="status"),
) -> ThreatList:
    return await service.list_threats(
        limit=limit,
        offset=offset,
        severity=severity,
        status=status_filter,
    )


@router.get("/{threat_id}", response_model=ThreatRead)
async def get_threat(
    threat_id: UUID,
    service: Annotated[ThreatService, Depends(get_threat_service)],
    claims: Annotated[dict, Depends(authenticated_user)],
) -> ThreatRead:
    return await service.get_threat(threat_id)


@router.patch("/{threat_id}", response_model=ThreatRead)
async def update_threat(
    threat_id: UUID,
    payload: ThreatUpdate,
    service: Annotated[ThreatService, Depends(get_threat_service)],
    claims: Annotated[dict, Depends(analyst_or_admin)],
) -> ThreatRead:
    return await service.update_threat(threat_id, payload)


@router.delete("/{threat_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_threat(
    threat_id: UUID,
    service: Annotated[ThreatService, Depends(get_threat_service)],
    claims: Annotated[dict, Depends(admin_only)],
) -> Response:
    await service.delete_threat(threat_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
