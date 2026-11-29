from typing import Generic, TypeVar
from uuid import UUID

from sqlalchemy import Select, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import Base

ModelT = TypeVar("ModelT", bound=Base)


class BaseRepository(Generic[ModelT]):
    model: type[ModelT]

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, **values: object) -> ModelT:
        item = self.model(**values)
        self.session.add(item)
        await self.session.commit()
        await self.session.refresh(item)
        return item

    async def get(self, item_id: UUID) -> ModelT | None:
        return await self.session.get(self.model, item_id)

    async def list(self, *, limit: int = 25, offset: int = 0) -> tuple[list[ModelT], int]:
        statement: Select[tuple[ModelT]] = select(self.model).limit(limit).offset(offset)
        count_statement = select(func.count()).select_from(self.model)
        total = await self.session.scalar(count_statement)
        result = await self.session.scalars(statement)
        return list(result.all()), int(total or 0)

    async def update(self, item: ModelT, **values: object) -> ModelT:
        for key, value in values.items():
            setattr(item, key, value)
        await self.session.commit()
        await self.session.refresh(item)
        return item
