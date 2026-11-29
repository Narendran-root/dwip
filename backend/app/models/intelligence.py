import enum
from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime, Enum, Float, Index, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB, UUID as PostgresUUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class IntelligenceStatus(str, enum.Enum):
    RAW = "raw"
    PROCESSED = "processed"
    ENRICHED = "enriched"
    ARCHIVED = "archived"


class IntelligenceItem(Base):
    __tablename__ = "intelligence_items"

    id: Mapped[UUID] = mapped_column(PostgresUUID(as_uuid=True), primary_key=True, default=uuid4)
    source: Mapped[str] = mapped_column(String(120), nullable=False)
    source_url: Mapped[str | None] = mapped_column(String(2048), nullable=True)
    title: Mapped[str | None] = mapped_column(String(255), nullable=True)
    raw_text: Mapped[str] = mapped_column(Text, nullable=False)
    cleaned_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    language: Mapped[str | None] = mapped_column(String(16), nullable=True)
    status: Mapped[IntelligenceStatus] = mapped_column(
        Enum(IntelligenceStatus, name="intelligence_status"),
        default=IntelligenceStatus.RAW,
    )
    risk_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    entities: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    threat_metadata: Mapped[dict] = mapped_column("item_metadata", JSONB, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        Index("ix_intelligence_status_created", "status", "created_at"),
        Index("ix_intelligence_source", "source"),
    )
