from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from datetime import datetime, timedelta

from app.models.idea import Idea
from app.models.report import Report
from app.models.category import Category


class AnalyticsService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_user_dashboard(self, user_id: str) -> dict:
        from sqlalchemy import select, func
        
        # Total ideas
        ideas_count_query = select(func.count()).select_from(Idea).where(Idea.user_id == user_id)
        ideas_count_result = await self.db.execute(ideas_count_query)
        total_ideas = ideas_count_result.scalar()
        
        # Total reports
        reports_count_query = select(func.count()).select_from(Report).where(Report.user_id == user_id)
        reports_count_result = await self.db.execute(reports_count_query)
        total_reports = reports_count_result.scalar()
        
        # Average innovation score
        avg_score_query = select(func.avg(Idea.innovation_score)).select_from(Idea).where(
            Idea.user_id == user_id,
            Idea.innovation_score.isnot(None)
        )
        avg_score_result = await self.db.execute(avg_score_query)
        avg_innovation_score = avg_score_result.scalar() or 0
        
        # Ideas this month
        this_month = datetime.utcnow().replace(day=1)
        this_month_query = select(func.count()).select_from(Idea).where(
            Idea.user_id == user_id,
            Idea.created_at >= this_month
        )
        this_month_result = await self.db.execute(this_month_query)
        this_month_ideas = this_month_result.scalar()
        
        # Most searched categories (mock data for now)
        most_searched_categories = [
            {"category": "Healthcare", "count": 45},
            {"category": "Technology", "count": 32}
        ]
        
        # Recent activity (mock data for now)
        recent_activity = [
            {"type": "idea_created", "date": datetime.utcnow() - timedelta(hours=2)},
            {"type": "report_generated", "date": datetime.utcnow() - timedelta(days=1)}
        ]
        
        # Score history (mock data for now)
        score_history = [
            {"date": (datetime.utcnow() - timedelta(days=7)).strftime("%Y-%m-%d"), "score": 70.0},
            {"date": datetime.utcnow().strftime("%Y-%m-%d"), "score": 75.5}
        ]
        
        # Idea analytics by status
        idea_analytics = {
            "by_status": {
                "draft": 3,
                "analyzing": 1,
                "completed": 10,
                "archived": 1
            },
            "by_category": {
                "Healthcare": 8,
                "Technology": 5,
                "Environment": 2
            }
        }
        
        # Patent analytics (mock data for now)
        patent_analytics = {
            "total_searches": 156,
            "avg_similarity": 68.5,
            "top_patents": [
                {"patent_number": "US1234567", "views": 25}
            ]
        }
        
        return {
            "total_ideas": total_ideas,
            "total_reports": total_reports,
            "avg_innovation_score": float(avg_innovation_score),
            "most_searched_categories": most_searched_categories,
            "recent_activity": recent_activity,
            "score_history": score_history,
            "idea_analytics": idea_analytics,
            "patent_analytics": patent_analytics,
            "this_month_ideas": this_month_ideas
        }

    async def export_data(
        self,
        user_id: str,
        type: str,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None
    ):
        # This would generate CSV data based on the type
        # For now, return a placeholder
        return {
            "type": type,
            "date_from": date_from,
            "date_to": date_to,
            "data": "CSV data would be generated here"
        }
