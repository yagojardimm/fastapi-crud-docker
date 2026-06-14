from sqlalchemy import Column, String, Float, Integer, DateTime
from sqlalchemy.sql import func
import uuid
from app.database import Base

class Product(Base):
    __tablename__ = "products"

    # UUID como chave primária
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    name = Column(String(100), nullable=False, index=True)
    description = Column(String(500), nullable=True)
    price = Column(Float, nullable=False)
    stock = Column(Integer, nullable=False, default=0)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
