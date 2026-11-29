"""expand domain models

Revision ID: 0002_expand_domain_models
Revises: 0001_create_threats
Create Date: 2026-05-07
"""
from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = "0002_expand_domain_models"
down_revision: str | None = "0001_create_threats"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    user_role = postgresql.ENUM("ANALYST", "ADMIN", "VIEWER", name="user_role", create_type=False)
    intelligence_status = postgresql.ENUM("RAW", "PROCESSED", "ENRICHED", "ARCHIVED", name="intelligence_status", create_type=False)
    alert_status = postgresql.ENUM("OPEN", "ACKNOWLEDGED", "RESOLVED", "FALSE_POSITIVE", name="alert_status", create_type=False)
    case_status = postgresql.ENUM("OPEN", "IN_REVIEW", "CLOSED", name="case_status", create_type=False)
    for enum in (user_role, intelligence_status, alert_status, case_status):
        enum.create(op.get_bind(), checkfirst=True)

    op.create_table(
        "users",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("email", sa.String(length=320), nullable=False),
        sa.Column("full_name", sa.String(length=160), nullable=False),
        sa.Column("hashed_password", sa.String(length=255), nullable=False),
        sa.Column("role", user_role, nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_users")),
        sa.UniqueConstraint("email", name=op.f("uq_users_email")),
    )
    op.create_index("ix_users_email", "users", ["email"])

    op.create_table(
        "intelligence_items",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("source", sa.String(length=120), nullable=False),
        sa.Column("source_url", sa.String(length=2048), nullable=True),
        sa.Column("title", sa.String(length=255), nullable=True),
        sa.Column("raw_text", sa.Text(), nullable=False),
        sa.Column("cleaned_text", sa.Text(), nullable=True),
        sa.Column("language", sa.String(length=16), nullable=True),
        sa.Column("status", intelligence_status, nullable=False),
        sa.Column("risk_score", sa.Float(), nullable=False),
        sa.Column("entities", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("item_metadata", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_intelligence_items")),
    )
    op.create_index("ix_intelligence_source", "intelligence_items", ["source"])
    op.create_index("ix_intelligence_status_created", "intelligence_items", ["status", "created_at"])

    op.create_table(
        "alerts",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("severity", sa.String(length=32), nullable=False),
        sa.Column("status", alert_status, nullable=False),
        sa.Column("score", sa.Float(), nullable=False),
        sa.Column("context", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_alerts")),
    )
    op.create_index("ix_alerts_status_created", "alerts", ["status", "created_at"])

    op.create_table(
        "cases",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("summary", sa.Text(), nullable=False),
        sa.Column("status", case_status, nullable=False),
        sa.Column("priority", sa.String(length=32), nullable=False),
        sa.Column("tags", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_cases")),
    )
    op.create_index("ix_cases_status_created", "cases", ["status", "created_at"])

    op.create_table(
        "threat_actors",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("handle", sa.String(length=160), nullable=False),
        sa.Column("actor_type", sa.String(length=80), nullable=False),
        sa.Column("confidence_score", sa.Float(), nullable=False),
        sa.Column("attributes", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_threat_actors")),
    )
    op.create_index("ix_threat_actors_handle", "threat_actors", ["handle"])


def downgrade() -> None:
    op.drop_index("ix_threat_actors_handle", table_name="threat_actors")
    op.drop_table("threat_actors")
    op.drop_index("ix_cases_status_created", table_name="cases")
    op.drop_table("cases")
    op.drop_index("ix_alerts_status_created", table_name="alerts")
    op.drop_table("alerts")
    op.drop_index("ix_intelligence_status_created", table_name="intelligence_items")
    op.drop_index("ix_intelligence_source", table_name="intelligence_items")
    op.drop_table("intelligence_items")
    op.drop_index("ix_users_email", table_name="users")
    op.drop_table("users")
    for name in ("case_status", "alert_status", "intelligence_status", "user_role"):
        postgresql.ENUM(name=name).drop(op.get_bind(), checkfirst=True)
