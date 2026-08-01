from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from app.services.embedding_service import EmbeddingService
from app.services.similarity_service import SimilarityService


class SearchService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.embedding_service = EmbeddingService(db)
        self.similarity_service = SimilarityService(db)

    async def search_patents(
        self,
        query: str,
        page: int = 1,
        limit: int = 20,
        min_similarity: float = 50,
        status: Optional[str] = None,
        owner: Optional[str] = None,
        year_from: Optional[int] = None,
        year_to: Optional[int] = None
    ) -> dict:
        # Generate embedding for query
        query_embedding = await self.embedding_service.generate_embedding(query)
        
        # Search in ChromaDB
        similar_patents = await self.similarity_service.search_patents(
            query_embedding,
            n_results=limit * 2  # Get more results for filtering
        )
        
        # Filter results
        filtered_results = []
        for patent in similar_patents:
            if patent["similarity_score"] >= min_similarity:
                if status and patent.get("status") != status:
                    continue
                if owner and patent.get("owner") != owner:
                    continue
                if year_from and patent.get("publication_year") < year_from:
                    continue
                if year_to and patent.get("publication_year") > year_to:
                    continue
                filtered_results.append(patent)
        
        # Paginate
        start = (page - 1) * limit
        end = start + limit
        paginated_results = filtered_results[start:end]
        
        return {
            "query": query,
            "items": paginated_results,
            "total": len(filtered_results),
            "page": page,
            "limit": limit
        }

    async def search_products(
        self,
        query: str,
        page: int = 1,
        limit: int = 20,
        min_similarity: float = 50,
        category: Optional[str] = None,
        company: Optional[str] = None,
        year_from: Optional[int] = None,
        year_to: Optional[int] = None
    ) -> dict:
        # Generate embedding for query
        query_embedding = await self.embedding_service.generate_embedding(query)
        
        # Search in ChromaDB
        similar_products = await self.similarity_service.search_products(
            query_embedding,
            n_results=limit * 2
        )
        
        # Filter results
        filtered_results = []
        for product in similar_products:
            if product["similarity_score"] >= min_similarity:
                if category and product.get("category") != category:
                    continue
                if company and product.get("company") != company:
                    continue
                if year_from and product.get("launch_year") < year_from:
                    continue
                if year_to and product.get("launch_year") > year_to:
                    continue
                filtered_results.append(product)
        
        # Paginate
        start = (page - 1) * limit
        end = start + limit
        paginated_results = filtered_results[start:end]
        
        return {
            "query": query,
            "items": paginated_results,
            "total": len(filtered_results),
            "page": page,
            "limit": limit
        }

    async def calculate_similarity(self, text1: str, text2: str) -> dict:
        # Generate embeddings
        embedding1 = await self.embedding_service.generate_embedding(text1)
        embedding2 = await self.embedding_service.generate_embedding(text2)
        
        # Calculate similarity
        similarity_score = await self.similarity_service.calculate_similarity(
            embedding1,
            embedding2
        )
        
        return {
            "similarity_score": similarity_score,
            "text1": text1,
            "text2": text2
        }
