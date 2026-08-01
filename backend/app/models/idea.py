import uuid
from sqlalchemy import Column, String, Text, Boolean, DateTime, ForeignKey, Numeric, Enum as SQLEnum
from sqlalchemy.orm import relationship
import enum

from app.db.base import Base, TimestampMixin


class IdeaStatus(str, enum.Enum):
    DRAFT = "draft"
    ANALYZING = "analyzing"
    COMPLETED = "completed"
    ARCHIVED = "archived"


class Idea(Base, TimestampMixin):
    __tablename__ = "ideas"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    category_id = Column(String(36), ForeignKey("categories.id"), nullable=True, index=True)
    status = Column(SQLEnum(IdeaStatus), default=IdeaStatus.DRAFT, nullable=False, index=True)
    is_draft = Column(Boolean, default=True, nullable=False)
    innovation_score = Column(Numeric(5, 2), nullable=True, index=True)

    # Relationships
    user = relationship("User", back_populates="ideas")
    category = relationship("Category", back_populates="ideas")
    files = relationship("IdeaFile", back_populates="idea", cascade="all, delete-orphan")
    report = relationship("Report", back_populates="idea", uselist=False)
