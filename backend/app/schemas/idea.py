from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID


class IdeaBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: str = Field(..., min_length=10)
    category_id: Optional[UUID] = None
    is_draft: bool = True


class IdeaCreate(IdeaBase):
    pass


class IdeaUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, min_length=10)
    category_id: Optional[UUID] = None
    is_draft: Optional[bool] = None


class CategoryResponse(BaseModel):
    id: UUID
    name: str
    slug: str

    class Config:
        from_attributes = True


class IdeaResponse(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: str
    category: Optional[CategoryResponse]
    status: str
    is_draft: bool
    innovation_score: Optional[float]
    created_at: datetime
    updated_at: datetime
    files_count: int = 0

    class Config:
        from_attributes = True


class IdeaFileResponse(BaseModel):
    id: UUID
    file_name: str
    file_path: str
    file_type: str
    file_size: int
    uploaded_at: datetime

    class Config:
        from_attributes = True
