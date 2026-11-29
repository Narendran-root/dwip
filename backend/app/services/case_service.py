from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ResourceNotFoundError
from app.repositories.case_repository import CaseRepository
from app.schemas.case import CaseCreate, CaseRead, CaseUpdate
from app.services.audit_service import AuditService


class CaseService:
    def __init__(self, session: AsyncSession) -> None:
        self.repository = CaseRepository(session)
        self.audit = AuditService(session)

    async def create_case(self, payload: CaseCreate) -> CaseRead:
        case = await self.repository.create(**payload.model_dump())
        return CaseRead.model_validate(case)

    async def list_cases(self, *, limit: int, offset: int) -> list[CaseRead]:
        cases, _ = await self.repository.list(limit=limit, offset=offset)
        return [CaseRead.model_validate(case) for case in cases]

    async def update_case(self, case_id, payload: CaseUpdate, *, actor_id: str | None) -> CaseRead:
        case = await self.repository.get(case_id)
        if case is None:
            raise ResourceNotFoundError("Case was not found.")
        update_data = payload.model_dump(exclude_unset=True, mode="json")
        case = await self.repository.update(case, **update_data)
        await self.audit.record(
            actor_id=actor_id,
            action="case.updated",
            resource_type="case",
            resource_id=str(case.id),
            details=update_data,
        )
        return CaseRead.model_validate(case)
