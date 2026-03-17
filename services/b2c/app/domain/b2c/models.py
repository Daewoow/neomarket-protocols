from typing import List, Optional
from uuid import UUID
from pydantic import BaseModel

class SkuImage(BaseModel):
    url: str
    order: int

class SkuCharacteristic(BaseModel):
    name: str
    value: str

class SkuShortDTO(BaseModel):
    id: UUID
    name: str
    price: float
    image: Optional[SkuImage] = None

class SkuDetailDTO(BaseModel):
    id: UUID
    name: str
    price: float
    quantity: int
    characteristics: List[SkuCharacteristic] = []
    images: List[SkuImage] = []

class ProductShortDTO(BaseModel):
    id: UUID
    title: str
    description: str
    min_price: float
