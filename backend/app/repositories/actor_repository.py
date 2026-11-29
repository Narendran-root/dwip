from sqlalchemy.ext.asyncio import AsyncSession

from app.models.actor import ThreatActor
from app.repositories.base import BaseRepository


class ActorRepository(BaseRepository[ThreatActor]):
    model = ThreatActor

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)
