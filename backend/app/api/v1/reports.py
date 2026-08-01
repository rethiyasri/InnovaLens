from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.api.deps import get_current_user
from app.schemas.report import ReportResponse
from app.services.report_service import ReportService
from app.models.user import User

router = APIRouter()


@router.get("", response_model=dict)
async def get_reports(
    page: int = 1,
    limit: int = 20,
    idea_id: str = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get user's reports with pagination"""
    report_service = ReportService(db)
    return await report_service.get_user_reports(
        user_id=current_user.id,
        page=page,
        limit=limit,
        idea_id=idea_id
    )


@router.get("/{report_id}", response_model=ReportResponse)
async def get_report(
    report_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get full report details"""
    report_service = ReportService(db)
    return await report_service.get_report(report_id, current_user.id)


@router.post("/{report_id}/download")
async def download_report(
    report_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate and download PDF report"""
    report_service = ReportService(db)
    return await report_service.download_report(report_id, current_user.id)


@router.delete("/{report_id}")
async def delete_report(
    report_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete a report"""
    report_service = ReportService(db)
    await report_service.delete_report(report_id, current_user.id)
    return {"success": True, "message": "Report deleted successfully"}
