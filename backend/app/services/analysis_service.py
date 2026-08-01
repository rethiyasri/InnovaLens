from sqlalchemy.ext.asyncio import AsyncSession

from app.services.embedding_service import EmbeddingService
from app.services.similarity_service import SimilarityService
from app.services.llm_service import LLMService
from app.models.idea import Idea, IdeaStatus


class AnalysisService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.embedding_service = EmbeddingService(db)
        self.similarity_service = SimilarityService(db)
        self.llm_service = LLMService()

    async def analyze_idea(self, idea_id: str):
        """Perform complete analysis of an idea"""
        # Get idea
        from sqlalchemy import select
        idea_query = select(Idea).where(Idea.id == idea_id)
        idea_result = await self.db.execute(idea_query)
        idea = idea_result.scalar_one_or_none()
        
        if not idea:
            raise ValueError("Idea not found")
        
        # Generate embedding for idea
        idea_embedding = await self.embedding_service.generate_embedding(
            f"{idea.title} {idea.description}"
        )
        
        # Store idea embedding
        await self.embedding_service.store_idea_embedding(
            idea_id=str(idea.id),
            title=idea.title,
            description=idea.description,
            metadata={
                "user_id": str(idea.user_id),
                "category_id": str(idea.category_id) if idea.category_id else None,
                "status": idea.status.value
            }
        )
        
        # Search for similar patents
        similar_patents = await self.similarity_service.search_patents(
            idea_embedding,
            n_results=10
        )
        
        # Search for similar products
        similar_products = await self.similarity_service.search_products(
            idea_embedding,
            n_results=10
        )
        
        # Generate AI analysis
        analysis = await self.llm_service.generate_innovation_analysis(
            idea_title=idea.title,
            idea_description=idea.description,
            similar_patents=similar_patents,
            similar_products=similar_products
        )
        
        # Update idea with innovation score
        idea.innovation_score = analysis["innovation_score"]
        idea.status = IdeaStatus.COMPLETED
        await self.db.commit()
        
        # Create report (this would be a separate service call)
        # For now, return the analysis
        
        return {
            "idea_id": idea_id,
            "innovation_score": analysis["innovation_score"],
            "analysis": analysis
        }
