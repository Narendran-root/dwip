from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_db_session, require_roles
from app.models.user import UserRole
from app.schemas.case import CaseCreate, CaseRead, CaseUpdate
from app.services.case_service import CaseService

router = APIRouter(prefix="/cases", tags=["cases"])
authenticated_user = require_roles(UserRole.VIEWER, UserRole.ANALYST, UserRole.ADMIN)
analyst_or_admin = require_roles(UserRole.ANALYST, UserRole.ADMIN)


def get_case_service(session: Annotated[AsyncSession, Depends(get_db_session)]) -> CaseService:
    return CaseService(session)


@router.post("", response_model=CaseRead, status_code=status.HTTP_201_CREATED)
async def create_case(
    payload: CaseCreate,
    service: Annotated[CaseService, Depends(get_case_service)],
    claims: Annotated[dict, Depends(analyst_or_admin)],
) -> CaseRead:
    return await service.create_case(payload)


@router.get("", response_model=list[CaseRead])
async def list_cases(
    service: Annotated[CaseService, Depends(get_case_service)],
    claims: Annotated[dict, Depends(authenticated_user)],
    limit: Annotated[int, Query(ge=1, le=100)] = 25,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[CaseRead]:
    return await service.list_cases(limit=limit, offset=offset)


@router.patch("/{case_id}", response_model=CaseRead)
async def update_case(
    case_id: UUID,
    payload: CaseUpdate,
    service: Annotated[CaseService, Depends(get_case_service)],
    claims: Annotated[dict, Depends(analyst_or_admin)],
) -> CaseRead:
    return await service.update_case(case_id, payload, actor_id=claims.get("sub"))
