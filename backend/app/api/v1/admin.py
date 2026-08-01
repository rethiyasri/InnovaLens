from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.api.deps import get_current_admin_user
from app.services.admin_service import AdminService
from app.models.user import User

router = APIRouter()


@router.get("/users")
async def get_all_users(
    page: int = 1,
    limit: int = 20,
    search: str = None,
    role: str = None,
    current_user: User = Depends(get_current_admin_user),
    db: AsyncSession = Depends(get_db)
):
    """Get all users (admin only)"""
    admin_service = AdminService(db)
    return await admin_service.get_all_users(
        page=page,
        limit=limit,
        search=search,
        role=role
    )


@router.put("/users/{user_id}/role")
async def update_user_role(
    user_id: str,
    role: str,
    current_user: User = Depends(get_current_admin_user),
    db: AsyncSession = Depends(get_db)
):
    """Update user role (admin only)"""
    admin_service = AdminService(db)
    await admin_service.update_user_role(user_id, role)
    return {"success": True, "message": "User role updated successfully"}


@router.put("/users/{user_id}/status")
async def update_user_status(
    user_id: str,
    is_active: bool,
    current_user: User = Depends(get_current_admin_user),
    db: AsyncSession = Depends(get_db)
):
    """Activate/deactivate user (admin only)"""
    admin_service = AdminService(db)
    await admin_service.update_user_status(user_id, is_active)
    return {"success": True, "message": "User status updated successfully"}


@router.delete("/users/{user_id}")
async def delete_user(
    user_id: str,
    current_user: User = Depends(get_current_admin_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete user (admin only)"""
    admin_service = AdminService(db)
    await admin_service.delete_user(user_id)
    return {"success": True, "message": "User deleted successfully"}
