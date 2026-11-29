from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.audit import AuditEvent
from app.repositories.base import BaseRepository


class AuditRepository(BaseRepository[AuditEvent]):
    model = AuditEvent

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)

    async def latest(self, *, limit: int = 100) -> list[AuditEvent]:
        result = await self.session.scalars(
            select(AuditEvent).order_by(AuditEvent.created_at.desc()).limit(limit)
        )
        return list(result.all())
