from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ResourceNotFoundError
from app.models.threat import ThreatSeverity, ThreatStatus
from app.repositories.threat_repository import ThreatRepository
from app.schemas.threat import ThreatCreate, ThreatList, ThreatRead, ThreatUpdate


class ThreatService:
    def __init__(self, session: AsyncSession) -> None:
        self.repository = ThreatRepository(session)

    async def create_threat(self, payload: ThreatCreate) -> ThreatRead:
        threat = await self.repository.create(payload)
        return ThreatRead.model_validate(threat)

    async def get_threat(self, threat_id: UUID) -> ThreatRead:
        threat = await self.repository.get(threat_id)
        if threat is None:
            raise ResourceNotFoundError("Threat was not found.")
        return ThreatRead.model_validate(threat)

    async def list_threats(
        self,
        *,
        limit: int,
        offset: int,
        severity: ThreatSeverity | None,
        status: ThreatStatus | None,
    ) -> ThreatList:
        threats, total = await self.repository.list(
            limit=limit,
            offset=offset,
            severity=severity,
            status=status,
        )
        return ThreatList(
            items=[ThreatRead.model_validate(threat) for threat in threats],
            total=total,
            limit=limit,
            offset=offset,
        )

    async def update_threat(self, threat_id: UUID, payload: ThreatUpdate) -> ThreatRead:
        threat = await self.repository.get(threat_id)
        if threat is None:
            raise ResourceNotFoundError("Threat was not found.")
        threat = await self.repository.update(threat, payload)
        return ThreatRead.model_validate(threat)

    async def delete_threat(self, threat_id: UUID) -> None:
        threat = await self.repository.get(threat_id)
        if threat is None:
            raise ResourceNotFoundError("Threat was not found.")
        await self.repository.delete(threat)
