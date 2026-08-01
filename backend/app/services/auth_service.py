from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

from app.schemas.user import UserCreate, UserLogin, AuthResponse, UserResponse
from app.repositories.user_repository import UserRepository
from app.core.security import (
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token
)
from app.models.user import User


class AuthService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.user_repo = UserRepository(User)

    async def register(self, user_data: UserCreate) -> AuthResponse:
        # Check if user already exists
        existing_user = await self.user_repo.get_by_email(self.db, user_data.email)
        if existing_user:
            raise ValueError("Email already registered")

        # Create user
        user = await self.user_repo.create(self.db, user_data)
        
        # Generate tokens
        access_token = create_access_token(data={"sub": str(user.id)})
        refresh_token = create_refresh_token(data={"sub": str(user.id)})

        return AuthResponse(
            user=UserResponse.model_validate(user),
            access_token=access_token,
            refresh_token=refresh_token
        )

    async def login(self, credentials: UserLogin) -> AuthResponse:
        # Find user by email
        user = await self.user_repo.get_by_email(self.db, credentials.email)
        if not user:
            raise ValueError("Invalid credentials")

        # Verify password
        if not verify_password(credentials.password, user.password_hash):
            raise ValueError("Invalid credentials")

        # Update last login
        user.last_login_at = datetime.utcnow()
        await self.db.commit()

        # Generate tokens
        access_token = create_access_token(data={"sub": str(user.id)})
        refresh_token = create_refresh_token(data={"sub": str(user.id)})

        return AuthResponse(
            user=UserResponse.model_validate(user),
            access_token=access_token,
            refresh_token=refresh_token
        )

    async def refresh_token(self, refresh_token: str) -> dict:
        payload = decode_token(refresh_token)
        user_id = payload.get("sub")
        
        if not user_id:
            raise ValueError("Invalid refresh token")
        
        user = await self.user_repo.get_by_id(self.db, user_id)
        if not user:
            raise ValueError("User not found")
        
        # Generate new tokens
        access_token = create_access_token(data={"sub": str(user.id)})
        new_refresh_token = create_refresh_token(data={"sub": str(user.id)})
        
        return {
            "access_token": access_token,
            "refresh_token": new_refresh_token
        }
