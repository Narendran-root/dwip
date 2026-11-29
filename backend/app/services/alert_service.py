from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ResourceNotFoundError
from app.repositories.alert_repository import AlertRepository
from app.schemas.alert import AlertCreate, AlertRead, AlertUpdate
from app.services.audit_service import AuditService


class AlertService:
    def __init__(self, session: AsyncSession) -> None:
        self.repository = AlertRepository(session)
        self.audit = AuditService(session)

    async def create_alert(self, payload: AlertCreate) -> AlertRead:
        alert = await self.repository.create(**payload.model_dump())
        return AlertRead.model_validate(alert)

    async def list_alerts(self, *, limit: int, offset: int) -> list[AlertRead]:
        alerts, _ = await self.repository.list(limit=limit, offset=offset)
        return [AlertRead.model_validate(alert) for alert in alerts]

    async def update_alert(self, alert_id, payload: AlertUpdate, *, actor_id: str | None) -> AlertRead:
        alert = await self.repository.get(alert_id)
        if alert is None:
            raise ResourceNotFoundError("Alert was not found.")
        update_data = payload.model_dump(exclude_unset=True, mode="json")
        alert = await self.repository.update(alert, **update_data)
        await self.audit.record(
            actor_id=actor_id,
            action="alert.updated",
            resource_type="alert",
            resource_id=str(alert.id),
            details=update_data,
        )
        return AlertRead.model_validate(alert)
