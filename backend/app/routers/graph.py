from typing import Annotated

from fastapi import APIRouter, Depends

from app.dependencies import require_roles
from app.models.user import UserRole
from app.schemas.actor import ThreatActorCreate
from app.services.graph_service import GraphService

router = APIRouter(prefix="/graph", tags=["graph"])


@router.post("/actor-projection")
async def actor_projection(
    payload: ThreatActorCreate,
    claims: Annotated[dict, Depends(require_roles(UserRole.ANALYST, UserRole.ADMIN))],
) -> dict:
    return await GraphService().build_actor_projection(payload)
