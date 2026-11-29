from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.models.intelligence import IntelligenceStatus


class IntelligenceCreate(BaseModel):
    source: str = Field(min_length=2, max_length=120)
    source_url: str | None = Field(default=None, max_length=2048)
    title: str | None = Field(default=None, max_length=255)
    raw_text: str = Field(min_length=1)
    threat_metadata: dict = Field(default_factory=dict)


class IntelligenceRead(IntelligenceCreate):
    id: UUID
    cleaned_text: str | None
    language: str | None
    status: IntelligenceStatus
    risk_score: float
    entities: dict
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class IntelligenceList(BaseModel):
    items: list[IntelligenceRead]
    total: int
    limit: int
    offset: int


class IntelligenceAnalysisRead(BaseModel):
    cleaned_text: str
    language: str | None
    entities: dict
    classification: dict
    graph: dict | None = None
    alert_created: bool = False
