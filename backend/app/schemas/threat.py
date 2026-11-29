from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.models.threat import ThreatSeverity, ThreatStatus


class ThreatBase(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    description: str = Field(min_length=10)
    source: str = Field(min_length=2, max_length=120)
    severity: ThreatSeverity = ThreatSeverity.MEDIUM
    confidence_score: float = Field(default=0.0, ge=0.0, le=1.0)
    risk_score: float = Field(default=0.0, ge=0.0, le=100.0)
    raw_payload: dict = Field(default_factory=dict)


class ThreatCreate(ThreatBase):
    pass


class ThreatUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=255)
    description: str | None = Field(default=None, min_length=10)
    source: str | None = Field(default=None, min_length=2, max_length=120)
    severity: ThreatSeverity | None = None
    status: ThreatStatus | None = None
    confidence_score: float | None = Field(default=None, ge=0.0, le=1.0)
    risk_score: float | None = Field(default=None, ge=0.0, le=100.0)
    raw_payload: dict | None = None


class ThreatRead(ThreatBase):
    id: UUID
    status: ThreatStatus
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ThreatList(BaseModel):
    items: list[ThreatRead]
    total: int
    limit: int
    offset: int
