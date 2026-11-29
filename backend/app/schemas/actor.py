from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ThreatActorCreate(BaseModel):
    handle: str = Field(min_length=2, max_length=160)
    actor_type: str = Field(default="unknown", max_length=80)
    confidence_score: float = Field(default=0.0, ge=0.0, le=1.0)
    attributes: dict = Field(default_factory=dict)


class ThreatActorRead(ThreatActorCreate):
    id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
