import uuid
from sqlalchemy import Column, String, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship

from app.db.base import Base, TimestampMixin


class Bookmark(Base, TimestampMixin):
    __tablename__ = "bookmarks"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    patent_id = Column(String(36), ForeignKey("patents.id"), nullable=True, index=True)
    product_id = Column(String(36), ForeignKey("products.id"), nullable=True, index=True)

    # Relationships
    user = relationship("User")
    patent = relationship("Patent")
    product = relationship("Product")

    __table_args__ = (
        CheckConstraint(
            "(patent_id IS NOT NULL) OR (product_id IS NOT NULL)",
            name="check_patent_or_product"
        ),
    )
