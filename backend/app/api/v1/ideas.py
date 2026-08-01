from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.db.session import get_db
from app.api.deps import get_current_user
from app.schemas.idea import IdeaCreate, IdeaUpdate, IdeaResponse, IdeaFileResponse
from app.services.idea_service import IdeaService
from app.models.user import User

router = APIRouter()


@router.get("", response_model=dict)
async def get_ideas(
    page: int = 1,
    limit: int = 20,
    status: str = None,
    category_id: str = None,
    search: str = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get user's ideas with pagination"""
    idea_service = IdeaService(db)
    return await idea_service.get_user_ideas(
        user_id=current_user.id,
        page=page,
        limit=limit,
        status=status,
        category_id=category_id,
        search=search
    )


@router.get("/{idea_id}", response_model=IdeaResponse)
async def get_idea(
    idea_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get idea details"""
    idea_service = IdeaService(db)
    return await idea_service.get_idea(idea_id, current_user.id)


@router.post("", response_model=IdeaResponse)
async def create_idea(
    idea_data: IdeaCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create a new idea"""
    idea_service = IdeaService(db)
    return await idea_service.create_idea(current_user.id, idea_data)


@router.put("/{idea_id}", response_model=IdeaResponse)
async def update_idea(
    idea_id: str,
    idea_data: IdeaUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Update an idea"""
    idea_service = IdeaService(db)
    return await idea_service.update_idea(idea_id, current_user.id, idea_data)


@router.delete("/{idea_id}")
async def delete_idea(
    idea_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete an idea"""
    idea_service = IdeaService(db)
    await idea_service.delete_idea(idea_id, current_user.id)
    return {"success": True, "message": "Idea deleted successfully"}


@router.post("/{idea_id}/analyze")
async def analyze_idea(
    idea_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Trigger analysis for an idea"""
    idea_service = IdeaService(db)
    return await idea_service.analyze_idea(idea_id, current_user.id)


@router.post("/{idea_id}/files", response_model=dict)
async def upload_files(
    idea_id: str,
    files: List[UploadFile] = File(...),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Upload files for an idea"""
    idea_service = IdeaService(db)
    return await idea_service.upload_files(idea_id, current_user.id, files)


@router.delete("/{idea_id}/files/{file_id}")
async def delete_file(
    idea_id: str,
    file_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete a file from an idea"""
    idea_service = IdeaService(db)
    await idea_service.delete_file(idea_id, file_id, current_user.id)
    return {"success": True, "message": "File deleted successfully"}
