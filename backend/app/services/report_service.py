from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from app.schemas.report import ReportResponse
from app.repositories.base import BaseRepository
from app.models.report import Report


class ReportService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.report_repo = BaseRepository(Report, None, None)

    async def get_user_reports(
        self,
        user_id: str,
        page: int = 1,
        limit: int = 20,
        idea_id: Optional[str] = None
    ) -> dict:
        from sqlalchemy import select, func
        from app.models.idea import Idea
        
        query = select(Report, Idea.title).join(Idea, Report.idea_id == Idea.id).where(Report.user_id == user_id)
        
        if idea_id:
            query = query.where(Report.idea_id == idea_id)
        
        # Get total count
        count_query = select(func.count()).select_from(query.subquery())
        total_result = await self.db.execute(count_query)
        total = total_result.scalar()
        
        # Get paginated results
        query = query.order_by(Report.generated_at.desc()).offset((page - 1) * limit).limit(limit)
        result = await self.db.execute(query)
        reports = result.all()
        
        items = []
        for report, idea_title in reports:
            items.append({
                "id": report.id,
                "idea_id": report.idea_id,
                "idea_title": idea_title,
                "title": report.title,
                "innovation_score": float(report.innovation_score) if report.innovation_score else None,
                "generated_at": report.generated_at,
                "pdf_path": report.pdf_path
            })
        
        return {
            "items": items,
            "total": total,
            "page": page,
            "limit": limit,
            "pages": (total + limit - 1) // limit
        }

    async def get_report(self, report_id: str, user_id: str) -> dict:
        report = await self.report_repo.get_by_id(self.db, report_id)
        if not report or report.user_id != user_id:
            raise ValueError("Report not found")
        
        return {
            "id": report.id,
            "idea_id": report.idea_id,
            "idea_title": "",  # Would need to join with Idea table
            "title": report.title,
            "executive_summary": report.executive_summary,
            "innovation_score": float(report.innovation_score) if report.innovation_score else None,
            "score_breakdown": report.score_breakdown,
            "market_gaps": report.market_gaps,
            "tech_recommend": report.tech_recommend,
            "ai_suggestions": report.ai_suggestions,
            "similar_patents": report.similar_patents,
            "similar_products": report.similar_products,
            "generated_at": report.generated_at,
            "pdf_path": report.pdf_path
        }

    async def download_report(self, report_id: str, user_id: str):
        report = await self.report_repo.get_by_id(self.db, report_id)
        if not report or report.user_id != user_id:
            raise ValueError("Report not found")
        
        if not report.pdf_path:
            raise ValueError("PDF not generated yet")
        
        # Return file path or generate PDF on the fly
        return {"pdf_path": report.pdf_path}

    async def delete_report(self, report_id: str, user_id: str):
        report = await self.report_repo.get_by_id(self.db, report_id)
        if not report or report.user_id != user_id:
            raise ValueError("Report not found")
        
        await self.report_repo.delete(self.db, report_id)
