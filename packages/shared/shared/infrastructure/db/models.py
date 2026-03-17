import enum
import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, ForeignKey, Enum, Float, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from .session import Base

class ProductStatusEnum(str, enum.Enum):
    CREATED = "CREATED"
    ON_MODERATION = "ON_MODERATION"
    MODERATED = "MODERATED"
    BLOCKED = "BLOCKED"

class Category(Base):
    __tablename__ = "categories"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)

    products = relationship("Product", back_populates="category")

class Product(Base):
    __tablename__ = "products"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    status = Column(Enum(ProductStatusEnum), default=ProductStatusEnum.CREATED)
    category_id = Column(UUID(as_uuid=True), ForeignKey("categories.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    category = relationship("Category", back_populates="products")
    images = relationship("ProductImage", back_populates="product", cascade="all, delete-orphan", lazy="selectin")
    characteristics = relationship("ProductCharacteristic", back_populates="product", cascade="all, delete-orphan", lazy="selectin")
    skus = relationship("SKU", back_populates="product", cascade="all, delete-orphan", lazy="selectin")

class ProductImage(Base):
    __tablename__ = "product_images"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    url = Column(String, nullable=False)
    ordering = Column(Integer, default=0)

    product = relationship("Product", back_populates="images")

class ProductCharacteristic(Base):
    __tablename__ = "product_characteristics"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    name = Column(String, nullable=False)
    value = Column(String, nullable=False)
    
    product = relationship("Product", back_populates="characteristics")

class SKU(Base):
    __tablename__ = "skus"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, default=0)

    product = relationship("Product", back_populates="skus")
    images = relationship("SKUImage", back_populates="sku", cascade="all, delete-orphan", lazy="selectin")
    characteristics = relationship("SKUCharacteristic", back_populates="sku", cascade="all, delete-orphan", lazy="selectin")

class SKUImage(Base):
    __tablename__ = "sku_images"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    sku_id = Column(UUID(as_uuid=True), ForeignKey("skus.id"), nullable=False)
    url = Column(String, nullable=False)
    ordering = Column(Integer, default=0)
    
    sku = relationship("SKU", back_populates="images")

class SKUCharacteristic(Base):
    __tablename__ = "sku_characteristics"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    sku_id = Column(UUID(as_uuid=True), ForeignKey("skus.id"), nullable=False)
    name = Column(String, nullable=False)
    value = Column(String, nullable=False)
    
    sku = relationship("SKU", back_populates="characteristics")
