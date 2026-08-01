from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from app.repositories.user_repository import UserRepository
from app.models.user import User


class AdminService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.user_repo = UserRepository(User)

    async def get_all_users(
        self,
        page: int = 1,
        limit: int = 20,
        search: Optional[str] = None,
        role: Optional[str] = None
    ) -> dict:
        from sqlalchemy import select, func, or_
        from app.models.idea import Idea
        from app.models.report import Report
        
        query = select(User)
        
        if search:
            query = query.where(or_(
                User.email.ilike(f"%{search}%"),
                User.full_name.ilike(f"%{search}%")
            ))
        
        if role:
            query = query.where(User.role == role)
        
        # Get total count
        count_query = select(func.count()).select_from(query.subquery())
        total_result = await self.db.execute(count_query)
        total = total_result.scalar()
        
        # Get paginated results
        query = query.order_by(User.created_at.desc()).offset((page - 1) * limit).limit(limit)
        result = await self.db.execute(query)
        users = result.scalars().all()
        
        items = []
        for user in users:
            # Get ideas count
            ideas_count_query = select(func.count()).select_from(Idea).where(Idea.user_id == user.id)
            ideas_count_result = await self.db.execute(ideas_count_query)
            ideas_count = ideas_count_result.scalar()
            
            # Get reports count
            reports_count_query = select(func.count()).select_from(Report).where(Report.user_id == user.id)
            reports_count_result = await self.db.execute(reports_count_query)
            reports_count = reports_count_result.scalar()
            
            items.append({
                "id": user.id,
                "email": user.email,
                "full_name": user.full_name,
                "role": user.role,
                "is_verified": user.is_verified,
                "is_active": user.is_active,
                "created_at": user.created_at,
                "last_login_at": user.last_login_at,
                "ideas_count": ideas_count,
                "reports_count": reports_count
            })
        
        return {
            "items": items,
            "total": total,
            "page": page,
            "limit": limit,
            "pages": (total + limit - 1) // limit
        }

    async def update_user_role(self, user_id: str, role: str):
        user = await self.user_repo.get_by_id(self.db, user_id)
        if not user:
            raise ValueError("User not found")
        
        user.role = role
        await self.db.commit()

    async def update_user_status(self, user_id: str, is_active: bool):
        user = await self.user_repo.get_by_id(self.db, user_id)
        if not user:
            raise ValueError("User not found")
        
        user.is_active = is_active
        await self.db.commit()

    async def delete_user(self, user_id: str):
        user = await self.user_repo.get_by_id(self.db, user_id)
        if not user:
            raise ValueError("User not found")
        
        await self.user_repo.delete(self.db, user_id)
