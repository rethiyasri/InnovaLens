import uuid
from sqlalchemy import Column, String, ForeignKey, Numeric, UniqueConstraint
from sqlalchemy.orm import relationship

from app.db.base import Base


class ReportPatent(Base):
    __tablename__ = "report_patents"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    report_id = Column(String(36), ForeignKey("reports.id"), nullable=False, index=True)
    patent_id = Column(String(36), ForeignKey("patents.id"), nullable=False, index=True)
    similarity_score = Column(Numeric(5, 2), nullable=False)

    # Relationships
    report = relationship("Report", back_populates="report_patents")
    patent = relationship("Patent")

    __table_args__ = (UniqueConstraint("report_id", "patent_id", name="unique_report_patent"),)
