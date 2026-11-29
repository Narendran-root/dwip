from uuid import uuid4
from datetime import UTC, datetime

import asyncio

from app.models.alert import AlertStatus
from app.models.case import CaseStatus
from app.schemas.alert import AlertUpdate
from app.schemas.case import CaseUpdate
from app.services.alert_service import AlertService
from app.services.case_service import CaseService


class _FakeEntity:
    def __init__(self) -> None:
        self.id = uuid4()
        self.title = "Title"
        self.description = "Description"
        self.severity = "high"
        self.status = AlertStatus.OPEN
        self.score = 80.0
        self.context = {}
        self.summary = "Summary"
        self.priority = "high"
        self.tags = []
        self.linked_items = {}
        self.created_at = datetime(2026, 5, 25, tzinfo=UTC)
        self.updated_at = datetime(2026, 5, 25, tzinfo=UTC)


class _FakeRepository:
    def __init__(self, entity: _FakeEntity) -> None:
        self.entity = entity

    async def get(self, item_id):
        return self.entity

    async def update(self, item, **values):
        for key, value in values.items():
            setattr(item, key, value)
        return item


class _FakeAudit:
    def __init__(self) -> None:
        self.events = []

    async def record(self, **event):
        self.events.append(event)


def test_alert_update_records_audit_event() -> None:
    service = AlertService.__new__(AlertService)
    service.repository = _FakeRepository(_FakeEntity())
    service.audit = _FakeAudit()

    result = asyncio.run(
        service.update_alert(uuid4(), AlertUpdate(status=AlertStatus.ACKNOWLEDGED), actor_id="u1")
    )

    assert result.status == AlertStatus.ACKNOWLEDGED
    assert service.audit.events[0]["action"] == "alert.updated"


def test_case_update_links_related_items() -> None:
    service = CaseService.__new__(CaseService)
    service.repository = _FakeRepository(_FakeEntity())
    service.audit = _FakeAudit()

    result = asyncio.run(
        service.update_case(
            uuid4(),
            CaseUpdate(status=CaseStatus.IN_REVIEW, linked_items={"alerts": ["a1"]}),
            actor_id="u1",
        )
    )

    assert result.status == CaseStatus.IN_REVIEW
    assert result.linked_items == {"alerts": ["a1"]}
