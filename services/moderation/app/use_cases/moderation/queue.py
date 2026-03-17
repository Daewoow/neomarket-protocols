from uuid import UUID
from app.domain.moderation.repositories import ModerationRepository
from app.domain.moderation.models import ProductModerationDTO

class ModerationInteractor:
    def __init__(self, repo: ModerationRepository):
        self.repo = repo

    async def get_next_product(self) -> ProductModerationDTO | None:
        return await self.repo.get_next_in_queue()

    async def approve(self, product_id: UUID) -> bool:
        return await self.repo.approve_product(product_id)

    async def decline(self, product_id: UUID, reason: str) -> bool:
        return await self.repo.decline_product(product_id, reason)
