import uuid
from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
import enum

from app.db.base import Base, TimestampMixin


class UserRole(str, enum.Enum):
    ADMIN = "admin"
    USER = "user"
    VIEWER = "viewer"


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=True)
    full_name = Column(String(255), nullable=True)
    avatar_url = Column(String(500), nullable=True)
    google_id = Column(String(255), unique=True, nullable=True, index=True)
    is_verified = Column(Boolean, default=False, nullable=False)
    role_id = Column(String(36), ForeignKey("roles.id"), default="user-role-id")
    is_active = Column(Boolean, default=True, nullable=False)
    last_login_at = Column(DateTime, nullable=True)

    # Relationships
    role = relationship("Role", back_populates="users")
    from app.models.idea import Idea
    ideas = relationship("Idea", back_populates="user", cascade="all, delete-orphan")
    from app.models.report import Report
    reports = relationship("Report", back_populates="user", cascade="all, delete-orphan")
