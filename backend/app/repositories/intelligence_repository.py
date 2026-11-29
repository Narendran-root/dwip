from sqlalchemy.ext.asyncio import AsyncSession

from app.models.intelligence import IntelligenceItem
from app.repositories.base import BaseRepository


class IntelligenceRepository(BaseRepository[IntelligenceItem]):
    model = IntelligenceItem

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)
