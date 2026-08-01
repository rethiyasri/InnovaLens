from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
import chromadb
from chromadb.config import Settings
import numpy as np

from app.config import settings


class SimilarityService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.chroma_client = chromadb.PersistentClient(path=settings.CHROMADB_PATH)

    async def calculate_similarity(self, embedding1: list, embedding2: list) -> float:
        """Calculate cosine similarity between two embeddings"""
        vec1 = np.array(embedding1)
        vec2 = np.array(embedding2)
        
        cosine_similarity = np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))
        return float(cosine_similarity * 100)

    async def search_patents(self, query_embedding: list, n_results: int = 10) -> List[dict]:
        """Search for similar patents in ChromaDB"""
        try:
            collection = self.chroma_client.get_collection("patents")
            results = collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results
            )
            
            patents = []
            if results['ids'] and results['ids'][0]:
                for i, patent_id in enumerate(results['ids'][0]):
                    patents.append({
                        "id": patent_id,
                        "similarity_score": float(results['distances'][0][i]) * 100,
                        "metadata": results['metadatas'][0][i] if results['metadatas'] else {}
                    })
            
            return patents
        except Exception as e:
            # Collection might not exist yet
            return []

    async def search_products(self, query_embedding: list, n_results: int = 10) -> List[dict]:
        """Search for similar products in ChromaDB"""
        try:
            collection = self.chroma_client.get_collection("products")
            results = collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results
            )
            
            products = []
            if results['ids'] and results['ids'][0]:
                for i, product_id in enumerate(results['ids'][0]):
                    products.append({
                        "id": product_id,
                        "similarity_score": float(results['distances'][0][i]) * 100,
                        "metadata": results['metadatas'][0][i] if results['metadatas'] else {}
                    })
            
            return products
        except Exception as e:
            # Collection might not exist yet
            return []

    async def search_ideas(self, query_embedding: list, n_results: int = 10) -> List[dict]:
        """Search for similar ideas in ChromaDB"""
        try:
            collection = self.chroma_client.get_collection("ideas")
            results = collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results
            )
            
            ideas = []
            if results['ids'] and results['ids'][0]:
                for i, idea_id in enumerate(results['ids'][0]):
                    ideas.append({
                        "id": idea_id,
                        "similarity_score": float(results['distances'][0][i]) * 100,
                        "metadata": results['metadatas'][0][i] if results['metadatas'] else {}
                    })
            
            return ideas
        except Exception as e:
            # Collection might not exist yet
            return []
