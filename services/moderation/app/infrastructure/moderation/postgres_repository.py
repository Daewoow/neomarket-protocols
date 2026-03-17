from uuid import UUID
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.domain.moderation.repositories import ModerationRepository
from app.domain.moderation.models import ProductModerationDTO
from shared.infrastructure.db.models import Product, ProductStatusEnum

class PostgresModerationRepository(ModerationRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_next_in_queue(self) -> Optional[ProductModerationDTO]:
        stmt = select(Product).where(Product.status == ProductStatusEnum.ON_MODERATION).limit(1)
        result = await self.session.execute(stmt)
        db_product = result.scalars().first()
        if not db_product:
            stmt_created = select(Product).where(Product.status == ProductStatusEnum.CREATED).limit(1)
            result = await self.session.execute(stmt_created)
            db_product = result.scalars().first()
            if not db_product:
                return None
            
            db_product.status = ProductStatusEnum.ON_MODERATION
            await self.session.commit()
            await self.session.refresh(db_product)

        return ProductModerationDTO(
            id=db_product.id,
            title=db_product.title,
            description=db_product.description,
            status=db_product.status.value
        )

    async def approve_product(self, product_id: UUID) -> bool:
        stmt = select(Product).where(Product.id == product_id)
        result = await self.session.execute(stmt)
        db_product = result.scalars().first()
        if not db_product:
            return False
        
        db_product.status = ProductStatusEnum.MODERATED
        await self.session.commit()
        return True

    async def decline_product(self, product_id: UUID, reason: str) -> bool:
        stmt = select(Product).where(Product.id == product_id)
        result = await self.session.execute(stmt)
        db_product = result.scalars().first()
        if not db_product:
            return False
        
        db_product.status = ProductStatusEnum.BLOCKED
        await self.session.commit()
        return True
