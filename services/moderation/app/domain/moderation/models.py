from uuid import UUID
from typing import Optional
from pydantic import BaseModel

class ModerationDecisionDTO(BaseModel):
    reason: Optional[str] = None

class ProductModerationDTO(BaseModel):
    id: UUID
    title: str
    description: str
    status: str
