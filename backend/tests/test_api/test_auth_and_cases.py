from datetime import UTC, datetime
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.models.case import CaseStatus
from app.models.user import UserRole
from app.routers.auth import get_auth_service
from app.routers.cases import analyst_or_admin, get_case_service
from app.routers.threats import authenticated_user
from app.schemas.case import CaseRead, CaseUpdate
from app.schemas.user import UserCreate, UserRead
from app.services.auth_service import AuthService


class FakeAuthService:
    async def register_user(self, payload: UserCreate) -> UserRead:
        return UserRead(
            id=uuid4(),
            email=payload.email,
            full_name=payload.full_name,
            role=UserRole.ANALYST,
            is_active=True,
            created_at=datetime.now(UTC),
        )


class FakeCaseService:
    async def update_case(self, case_id, payload: CaseUpdate, *, actor_id: str | None) -> CaseRead:
        return CaseRead(
            id=case_id,
            title="Investigation",
            summary="A case record for a validated intelligence lead.",
            priority="high",
            tags=[],
            linked_items={"alerts": ["alert-1"]},
            status=payload.status or CaseStatus.OPEN,
            created_at=datetime.now(UTC),
            updated_at=datetime.now(UTC),
        )


def test_registration_rejects_role_escalation() -> None:
    app = create_app()
    app.dependency_overrides[get_auth_service] = lambda: FakeAuthService()
    client = TestClient(app)

    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "new.analyst@example.com",
            "full_name": "New Analyst",
            "password": "StrongPassword123",
            "role": "admin",
        },
    )

    assert response.status_code == 422


def test_registration_always_creates_an_analyst() -> None:
    app = create_app()
    app.dependency_overrides[get_auth_service] = lambda: FakeAuthService()
    client = TestClient(app)

    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "new.analyst@example.com",
            "full_name": "New Analyst",
            "password": "StrongPassword123",
        },
    )

    assert response.status_code == 201
    assert response.json()["role"] == "analyst"


def test_case_status_patch_is_available_to_analysts() -> None:
    app = create_app()
    app.dependency_overrides[get_case_service] = lambda: FakeCaseService()
    app.dependency_overrides[analyst_or_admin] = lambda: {"sub": "analyst-1", "role": "analyst"}
    client = TestClient(app)
    case_id = uuid4()

    response = client.patch(f"/api/v1/cases/{case_id}", json={"status": "in_review"})

    assert response.status_code == 200
    assert response.json()["status"] == "in_review"


def test_protected_threat_list_requires_a_token() -> None:
    client = TestClient(create_app())

    response = client.get("/api/v1/threats")

    assert response.status_code == 403
