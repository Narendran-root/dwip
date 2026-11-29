from typing import Annotated

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_db_session, require_roles
from app.models.user import UserRole
from pydantic import BaseModel, Field

from app.schemas.intelligence import IntelligenceAnalysisRead, IntelligenceCreate, IntelligenceList, IntelligenceRead
from app.services.intelligence_service import IntelligenceService

router = APIRouter(prefix="/intelligence", tags=["intelligence"])
analyst_or_admin = require_roles(UserRole.ANALYST, UserRole.ADMIN)
authenticated_user = require_roles(UserRole.VIEWER, UserRole.ANALYST, UserRole.ADMIN)


class AnalyzeRequest(BaseModel):
    text: str = Field(min_length=1)


def get_intelligence_service(
    session: Annotated[AsyncSession, Depends(get_db_session)],
) -> IntelligenceService:
    return IntelligenceService(session)


@router.post("", response_model=IntelligenceRead, status_code=status.HTTP_201_CREATED)
async def ingest_intelligence(
    payload: IntelligenceCreate,
    service: Annotated[IntelligenceService, Depends(get_intelligence_service)],
    claims: Annotated[dict, Depends(analyst_or_admin)],
) -> IntelligenceRead:
    return await service.ingest(payload)


@router.post("/analyze", response_model=IntelligenceAnalysisRead)
async def analyze_intelligence_text(
    payload: AnalyzeRequest,
    service: Annotated[IntelligenceService, Depends(get_intelligence_service)],
    claims: Annotated[dict, Depends(analyst_or_admin)],
) -> IntelligenceAnalysisRead:
    return await service.analyze_text(payload.text)


@router.get("", response_model=IntelligenceList)
async def list_intelligence(
    service: Annotated[IntelligenceService, Depends(get_intelligence_service)],
    claims: Annotated[dict, Depends(authenticated_user)],
    limit: Annotated[int, Query(ge=1, le=100)] = 25,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> IntelligenceList:
    return await service.list_items(limit=limit, offset=offset)
