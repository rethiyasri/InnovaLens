import uuid
from sqlalchemy import Column, String, Text, Integer, Numeric, DateTime

from app.db.base import Base, TimestampMixin


class Product(Base, TimestampMixin):
    __tablename__ = "products"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(255), nullable=False, index=True)
    company = Column(String(255), nullable=True, index=True)
    category = Column(String(100), nullable=True, index=True)
    launch_year = Column(Integer, nullable=True)
    features = Column(Text, nullable=True)
    price = Column(Numeric(10, 2), nullable=True)
    website = Column(String(500), nullable=True)
    embedding_id = Column(String(100), nullable=True, index=True)
