import uuid
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Numeric, JSON
from sqlalchemy.orm import relationship

from app.db.base import Base, TimestampMixin


class Report(Base, TimestampMixin):
    __tablename__ = "reports"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    idea_id = Column(String(36), ForeignKey("ideas.id"), nullable=False, index=True)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    executive_summary = Column(Text, nullable=True)
    innovation_score = Column(Numeric(5, 2), nullable=True)
    market_gaps = Column(JSON, nullable=True)
    tech_recommend = Column(JSON, nullable=True)
    ai_suggestions = Column(JSON, nullable=True)
    similar_patents = Column(JSON, nullable=True)
    similar_products = Column(JSON, nullable=True)
    pdf_path = Column(String(500), nullable=True)

    # Relationships
    idea = relationship("Idea", back_populates="report")
    user = relationship("User", back_populates="reports")
    report_patents = relationship("ReportPatent", back_populates="report", cascade="all, delete-orphan")
