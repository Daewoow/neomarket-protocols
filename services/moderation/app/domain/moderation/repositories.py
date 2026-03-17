from uuid import UUID
from abc import ABC, abstractmethod
from typing import Optional
from app.domain.moderation.models import ProductModerationDTO, ModerationDecisionDTO

class ModerationRepository(ABC):
    @abstractmethod
    async def get_next_in_queue(self) -> Optional[ProductModerationDTO]:
        pass

    @abstractmethod
    async def approve_product(self, product_id: UUID) -> bool:
        pass

    @abstractmethod
    async def decline_product(self, product_id: UUID, reason: str) -> bool:
        pass
