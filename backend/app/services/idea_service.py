from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from fastapi import UploadFile
import uuid
import os

from app.schemas.idea import IdeaCreate, IdeaUpdate, IdeaResponse
from app.repositories.base import BaseRepository
from app.models.idea import Idea, IdeaStatus
from app.models.idea_file import IdeaFile
from app.models.category import Category
from app.config import settings


class IdeaService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.idea_repo = BaseRepository(Idea, IdeaCreate, IdeaUpdate)
        self.file_repo = BaseRepository(IdeaFile, None, None)

    async def get_user_ideas(
        self,
        user_id: str,
        page: int = 1,
        limit: int = 20,
        status: Optional[str] = None,
        category_id: Optional[str] = None,
        search: Optional[str] = None
    ) -> dict:
        from sqlalchemy import select, func, or_
        
        query = select(Idea).where(Idea.user_id == user_id)
        
        if status:
            query = query.where(Idea.status == status)
        if category_id:
            query = query.where(Idea.category_id == category_id)
        if search:
            query = query.where(or_(
                Idea.title.ilike(f"%{search}%"),
                Idea.description.ilike(f"%{search}%")
            ))
        
        # Get total count
        count_query = select(func.count()).select_from(query.subquery())
        total_result = await self.db.execute(count_query)
        total = total_result.scalar()
        
        # Get paginated results
        query = query.order_by(Idea.created_at.desc()).offset((page - 1) * limit).limit(limit)
        result = await self.db.execute(query)
        ideas = result.scalars().all()
        
        # Load files count for each idea
        ideas_with_counts = []
        for idea in ideas:
            from sqlalchemy import select
            files_count_query = select(func.count()).select_from(IdeaFile).where(IdeaFile.idea_id == idea.id)
            files_count_result = await self.db.execute(files_count_query)
            files_count = files_count_result.scalar()
            
            idea_dict = {
                "id": idea.id,
                "user_id": idea.user_id,
                "title": idea.title,
                "description": idea.description,
                "category": None,
                "status": idea.status.value,
                "is_draft": idea.is_draft,
                "innovation_score": float(idea.innovation_score) if idea.innovation_score else None,
                "created_at": idea.created_at,
                "updated_at": idea.updated_at,
                "files_count": files_count
            }
            
            if idea.category_id:
                category = await self.db.execute(select(Category).where(Category.id == idea.category_id))
                category_obj = category.scalar_one_or_none()
                if category_obj:
                    idea_dict["category"] = {
                        "id": category_obj.id,
                        "name": category_obj.name,
                        "slug": category_obj.slug
                    }
            
            ideas_with_counts.append(idea_dict)
        
        return {
            "items": ideas_with_counts,
            "total": total,
            "page": page,
            "limit": limit,
            "pages": (total + limit - 1) // limit
        }

    async def get_idea(self, idea_id: str, user_id: str) -> dict:
        idea = await self.idea_repo.get_by_id(self.db, idea_id)
        if not idea or idea.user_id != user_id:
            raise ValueError("Idea not found")
        
        # Get files
        from sqlalchemy import select
        files_query = select(IdeaFile).where(IdeaFile.idea_id == idea_id)
        files_result = await self.db.execute(files_query)
        files = files_result.scalars().all()
        
        idea_dict = {
            "id": idea.id,
            "user_id": idea.user_id,
            "title": idea.title,
            "description": idea.description,
            "category": None,
            "status": idea.status.value,
            "is_draft": idea.is_draft,
            "innovation_score": float(idea.innovation_score) if idea.innovation_score else None,
            "created_at": idea.created_at,
            "updated_at": idea.updated_at,
            "files": []
        }
        
        if idea.category_id:
            category = await self.db.execute(select(Category).where(Category.id == idea.category_id))
            category_obj = category.scalar_one_or_none()
            if category_obj:
                idea_dict["category"] = {
                    "id": category_obj.id,
                    "name": category_obj.name,
                    "slug": category_obj.slug
                }
        
        for file in files:
            idea_dict["files"].append({
                "id": file.id,
                "file_name": file.file_name,
                "file_path": file.file_path,
                "file_type": file.file_type,
                "file_size": file.file_size,
                "uploaded_at": file.uploaded_at
            })
        
        return idea_dict

    async def create_idea(self, user_id: str, idea_data: IdeaCreate) -> dict:
        idea_dict = idea_data.model_dump()
        idea_dict["user_id"] = user_id
        idea_dict["status"] = IdeaStatus.DRAFT if idea_data.is_draft else IdeaStatus.ANALYZING
        
        from app.schemas.idea import IdeaCreate as IC
        idea_create = IC(**idea_dict)
        idea = await self.idea_repo.create(self.db, idea_create)
        
        return {
            "id": idea.id,
            "user_id": idea.user_id,
            "title": idea.title,
            "description": idea.description,
            "category_id": str(idea.category_id) if idea.category_id else None,
            "status": idea.status.value,
            "is_draft": idea.is_draft,
            "created_at": idea.created_at,
            "updated_at": idea.updated_at
        }

    async def update_idea(self, idea_id: str, user_id: str, idea_data: IdeaUpdate) -> dict:
        idea = await self.idea_repo.get_by_id(self.db, idea_id)
        if not idea or idea.user_id != user_id:
            raise ValueError("Idea not found")
        
        updated_idea = await self.idea_repo.update(self.db, idea, idea_data)
        
        return {
            "id": updated_idea.id,
            "user_id": updated_idea.user_id,
            "title": updated_idea.title,
            "description": updated_idea.description,
            "category_id": str(updated_idea.category_id) if updated_idea.category_id else None,
            "updated_at": updated_idea.updated_at
        }

    async def delete_idea(self, idea_id: str, user_id: str):
        idea = await self.idea_repo.get_by_id(self.db, idea_id)
        if not idea or idea.user_id != user_id:
            raise ValueError("Idea not found")
        
        await self.idea_repo.delete(self.db, idea_id)

    async def analyze_idea(self, idea_id: str, user_id: str) -> dict:
        idea = await self.idea_repo.get_by_id(self.db, idea_id)
        if not idea or idea.user_id != user_id:
            raise ValueError("Idea not found")
        
        # Update status to analyzing
        idea.status = IdeaStatus.ANALYZING
        await self.db.commit()
        
        # In a real implementation, this would trigger a background task
        # to perform the analysis
        
        return {
            "idea_id": idea_id,
            "status": "analyzing",
            "message": "Analysis started"
        }

    async def upload_files(self, idea_id: str, user_id: str, files: List[UploadFile]) -> dict:
        idea = await self.idea_repo.get_by_id(self.db, idea_id)
        if not idea or idea.user_id != user_id:
            raise ValueError("Idea not found")
        
        uploaded_files = []
        
        # Create upload directory if it doesn't exist
        upload_dir = os.path.join(settings.UPLOAD_DIR, "ideas", str(idea_id))
        os.makedirs(upload_dir, exist_ok=True)
        
        for file in files:
            # Validate file type
            file_extension = file.filename.split(".")[-1].lower()
            if file_extension not in settings.ALLOWED_FILE_TYPES:
                raise ValueError(f"File type {file_extension} not allowed")
            
            # Validate file size
            file_content = await file.read()
            if len(file_content) > settings.MAX_FILE_SIZE:
                raise ValueError(f"File size exceeds maximum of {settings.MAX_FILE_SIZE} bytes")
            
            # Save file
            file_path = os.path.join(upload_dir, file.filename)
            with open(file_path, "wb") as f:
                f.write(file_content)
            
            # Create file record
            file_record = IdeaFile(
                idea_id=idea_id,
                file_name=file.filename,
                file_path=file_path,
                file_type=file_extension,
                file_size=len(file_content)
            )
            self.db.add(file_record)
            await self.db.commit()
            await self.db.refresh(file_record)
            
            uploaded_files.append({
                "id": file_record.id,
                "file_name": file_record.file_name,
                "file_path": file_record.file_path,
                "file_type": file_record.file_type,
                "file_size": file_record.file_size
            })
        
        return {"files": uploaded_files}

    async def delete_file(self, idea_id: str, file_id: str, user_id: str):
        idea = await self.idea_repo.get_by_id(self.db, idea_id)
        if not idea or idea.user_id != user_id:
            raise ValueError("Idea not found")
        
        file = await self.file_repo.get_by_id(self.db, file_id)
        if not file or file.idea_id != idea_id:
            raise ValueError("File not found")
        
        # Delete physical file
        if os.path.exists(file.file_path):
            os.remove(file.file_path)
        
        await self.file_repo.delete(self.db, file_id)
