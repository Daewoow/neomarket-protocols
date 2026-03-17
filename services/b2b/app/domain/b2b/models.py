from uuid import UUID
from typing import List, Optional
from pydantic import BaseModel

class ProductCreateDTO(BaseModel):
    title: str
    description: str
    category_id: Optional[UUID]

class ProductResponseDTO(BaseModel):
    id: UUID
    title: str
    description: str
    status: str

class SkuCreateDTO(BaseModel):
    product_id: UUID
    name: str
    price: float
    quantity: int
