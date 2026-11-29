"""create threats table

Revision ID: 0001_create_threats
Revises:
Create Date: 2026-05-07
"""
from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = "0001_create_threats"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    threat_severity = postgresql.ENUM(
        "LOW",
        "MEDIUM",
        "HIGH",
        "CRITICAL",
        name="threat_severity",
        create_type=False,
    )
    threat_status = postgresql.ENUM(
        "NEW",
        "TRIAGED",
        "INVESTIGATING",
        "MITIGATED",
        "DISMISSED",
        name="threat_status",
        create_type=False,
    )
    threat_severity.create(op.get_bind(), checkfirst=True)
    threat_status.create(op.get_bind(), checkfirst=True)

    op.create_table(
        "threats",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("source", sa.String(length=120), nullable=False),
        sa.Column("severity", threat_severity, nullable=False),
        sa.Column("status", threat_status, nullable=False),
        sa.Column("confidence_score", sa.Float(), nullable=False),
        sa.Column("risk_score", sa.Float(), nullable=False),
        sa.Column("raw_payload", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_threats")),
    )
    op.create_index("ix_threats_created_at", "threats", ["created_at"])
    op.create_index("ix_threats_severity_status", "threats", ["severity", "status"])
    op.create_index("ix_threats_source", "threats", ["source"])


def downgrade() -> None:
    op.drop_index("ix_threats_source", table_name="threats")
    op.drop_index("ix_threats_severity_status", table_name="threats")
    op.drop_index("ix_threats_created_at", table_name="threats")
    op.drop_table("threats")
    postgresql.ENUM(name="threat_status").drop(op.get_bind(), checkfirst=True)
    postgresql.ENUM(name="threat_severity").drop(op.get_bind(), checkfirst=True)
