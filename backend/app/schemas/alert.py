from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.models.alert import AlertStatus


class AlertCreate(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    description: str = Field(min_length=3)
    severity: str = Field(min_length=2, max_length=32)
    score: float = Field(default=0.0, ge=0.0, le=100.0)
    context: dict = Field(default_factory=dict)


class AlertRead(AlertCreate):
    id: UUID
    status: AlertStatus
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AlertUpdate(BaseModel):
    status: AlertStatus | None = None
    severity: str | None = Field(default=None, min_length=2, max_length=32)
    score: float | None = Field(default=None, ge=0.0, le=100.0)
    context: dict | None = None
