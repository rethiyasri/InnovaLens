import uuid
from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base, TimestampMixin


class Patent(Base, TimestampMixin):
    __tablename__ = "patents"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    patent_number = Column(String(100), unique=True, nullable=False, index=True)
    title = Column(String(500), nullable=False)
    abstract = Column(Text, nullable=True)
    owner = Column(String(255), nullable=True)
    publication_date = Column(DateTime, nullable=True, index=True)
    status = Column(String(50), nullable=True, index=True)
    url = Column(String(500), nullable=True)
    embedding_id = Column(String(100), nullable=True, index=True)

    # Relationships
    report_patents = relationship("ReportPatent", back_populates="patent")
