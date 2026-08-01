from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.api.deps import get_current_user
from app.services.bookmark_service import BookmarkService
from app.models.user import User

router = APIRouter()


@router.get("")
async def get_bookmarks(
    type: str = None,
    page: int = 1,
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get user's bookmarks"""
    bookmark_service = BookmarkService(db)
    return await bookmark_service.get_user_bookmarks(
        user_id=current_user.id,
        type=type,
        page=page,
        limit=limit
    )


@router.post("")
async def add_bookmark(
    patent_id: str = None,
    product_id: str = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Add a bookmark"""
    bookmark_service = BookmarkService(db)
    return await bookmark_service.add_bookmark(
        user_id=current_user.id,
        patent_id=patent_id,
        product_id=product_id
    )


@router.delete("/{bookmark_id}")
async def remove_bookmark(
    bookmark_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Remove a bookmark"""
    bookmark_service = BookmarkService(db)
    await bookmark_service.remove_bookmark(bookmark_id, current_user.id)
    return {"success": True, "message": "Bookmark removed successfully"}
