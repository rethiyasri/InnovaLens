from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.user import UserResponse, UserUpdate
from app.repositories.user_repository import UserRepository
from app.models.user import User


class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.user_repo = UserRepository(User)

    async def get_user_profile(self, user_id: str) -> UserResponse:
        user = await self.user_repo.get_by_id(self.db, user_id)
        if not user:
            raise ValueError("User not found")
        return UserResponse.model_validate(user)

    async def update_user_profile(self, user_id: str, user_data: UserUpdate) -> UserResponse:
        user = await self.user_repo.get_by_id(self.db, user_id)
        if not user:
            raise ValueError("User not found")
        
        updated_user = await self.user_repo.update(self.db, user, user_data)
        return UserResponse.model_validate(updated_user)
