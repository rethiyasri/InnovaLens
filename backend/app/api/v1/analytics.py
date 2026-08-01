from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.api.deps import get_current_user
from app.services.analytics_service import AnalyticsService
from app.models.user import User

router = APIRouter()


@router.get("/dashboard")
async def get_dashboard_analytics(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get dashboard analytics for current user"""
    analytics_service = AnalyticsService(db)
    return await analytics_service.get_user_dashboard(current_user.id)


@router.get("/export")
async def export_analytics(
    type: str,
    date_from: str = None,
    date_to: str = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Export analytics data as CSV"""
    analytics_service = AnalyticsService(db)
    return await analytics_service.export_data(
        user_id=current_user.id,
        type=type,
        date_from=date_from,
        date_to=date_to
    )
