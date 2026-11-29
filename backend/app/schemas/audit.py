from datetime import datetime

from pydantic import BaseModel


class AuditEventRead(BaseModel):
    id: str
    actor_id: str | None
    action: str
    resource_type: str
    resource_id: str | None
    details: dict
    created_at: datetime
