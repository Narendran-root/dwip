from uuid import uuid4
from datetime import datetime, timezone

import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.models.threat import ThreatStatus
from app.routers.threats import analyst_or_admin, get_threat_service
from app.schemas.threat import ThreatCreate, ThreatRead


class FakeThreatService:
    async def create_threat(self, payload: ThreatCreate) -> ThreatRead:
        return ThreatRead(
            id=uuid4(),
            title=payload.title,
            description=payload.description,
            source=payload.source,
            severity=payload.severity,
            status=ThreatStatus.NEW,
            confidence_score=payload.confidence_score,
            risk_score=payload.risk_score,
            raw_payload=payload.raw_payload,
            created_at=datetime(2026, 5, 7, tzinfo=timezone.utc),
            updated_at=datetime(2026, 5, 7, tzinfo=timezone.utc),
        )


@pytest.fixture
def client() -> TestClient:
    app = create_app()
    app.dependency_overrides[get_threat_service] = lambda: FakeThreatService()
    app.dependency_overrides[analyst_or_admin] = lambda: {"role": "analyst"}
    return TestClient(app)


def test_create_threat_validates_payload(client: TestClient) -> None:
    response = client.post(
        "/api/v1/threats",
        json={
            "title": "Marketplace credential dump",
            "description": "Actor advertised a credential archive tied to a finance target.",
            "source": "osint",
            "severity": "high",
            "confidence_score": 0.7,
            "risk_score": 72.0,
        },
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Marketplace credential dump"
