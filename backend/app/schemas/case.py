from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.models.case import CaseStatus


class CaseCreate(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    summary: str = Field(min_length=5)
    priority: str = Field(default="medium", max_length=32)
    tags: list[str] = Field(default_factory=list)
    linked_items: dict = Field(default_factory=dict)


class CaseRead(CaseCreate):
    id: UUID
    status: CaseStatus
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CaseUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=255)
    summary: str | None = Field(default=None, min_length=5)
    status: CaseStatus | None = None
    priority: str | None = Field(default=None, max_length=32)
    tags: list[str] | None = None
    linked_items: dict | None = None
