from uuid import UUID

from sqlalchemy import Select, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.threat import Threat, ThreatSeverity, ThreatStatus
from app.schemas.threat import ThreatCreate, ThreatUpdate


class ThreatRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, payload: ThreatCreate) -> Threat:
        threat = Threat(**payload.model_dump())
        self.session.add(threat)
        await self.session.commit()
        await self.session.refresh(threat)
        return threat

    async def get(self, threat_id: UUID) -> Threat | None:
        return await self.session.get(Threat, threat_id)

    async def list(
        self,
        *,
        limit: int,
        offset: int,
        severity: ThreatSeverity | None = None,
        status: ThreatStatus | None = None,
    ) -> tuple[list[Threat], int]:
        statement: Select[tuple[Threat]] = select(Threat).order_by(Threat.created_at.desc())
        count_statement = select(func.count()).select_from(Threat)

        if severity is not None:
            statement = statement.where(Threat.severity == severity)
            count_statement = count_statement.where(Threat.severity == severity)
        if status is not None:
            statement = statement.where(Threat.status == status)
            count_statement = count_statement.where(Threat.status == status)

        total = await self.session.scalar(count_statement)
        result = await self.session.scalars(statement.limit(limit).offset(offset))
        return list(result.all()), int(total or 0)

    async def update(self, threat: Threat, payload: ThreatUpdate) -> Threat:
        update_data = payload.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(threat, key, value)

        await self.session.commit()
        await self.session.refresh(threat)
        return threat

    async def delete(self, threat: Threat) -> None:
        await self.session.delete(threat)
        await self.session.commit()
