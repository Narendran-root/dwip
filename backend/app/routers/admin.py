from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_db_session, require_roles
from app.models.user import UserRole
from app.schemas.audit import AuditEventRead
from app.schemas.user import UserRead, UserUpdate
from app.services.audit_service import AuditService
from app.services.auth_service import AuthService

router = APIRouter(prefix="/admin", tags=["admin"])
admin_only = require_roles(UserRole.ADMIN)


def get_auth_service(session: Annotated[AsyncSession, Depends(get_db_session)]) -> AuthService:
    return AuthService(session)


@router.get("/users", response_model=list[UserRead])
async def list_users(
    service: Annotated[AuthService, Depends(get_auth_service)],
    claims: Annotated[dict, Depends(admin_only)],
) -> list[UserRead]:
    return await service.list_users()


@router.patch("/users/{user_id}", response_model=UserRead)
async def update_user(
    user_id: UUID,
    payload: UserUpdate,
    service: Annotated[AuthService, Depends(get_auth_service)],
    claims: Annotated[dict, Depends(admin_only)],
) -> UserRead:
    return await service.update_user(user_id, payload, actor_id=claims.get("sub"))


@router.get("/audit-events", response_model=list[AuditEventRead])
async def audit_events(
    session: Annotated[AsyncSession, Depends(get_db_session)],
    claims: Annotated[dict, Depends(admin_only)],
    limit: Annotated[int, Query(ge=1, le=500)] = 100,
) -> list[AuditEventRead]:
    events = await AuditService(session).latest(limit=limit)
    return [AuditEventRead.model_validate(event) for event in events]
