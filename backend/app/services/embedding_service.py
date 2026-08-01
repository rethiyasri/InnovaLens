from sqlalchemy.ext.asyncio import AsyncSession
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings

from app.config import settings


class EmbeddingService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.chroma_client = chromadb.PersistentClient(path=settings.CHROMADB_PATH)

    async def generate_embedding(self, text: str) -> list:
        """Generate embedding for text using sentence-transformers"""
        embedding = self.model.encode(text, convert_to_numpy=True)
        return embedding.tolist()

    async def store_patent_embedding(
        self,
        patent_id: str,
        patent_number: str,
        title: str,
        abstract: str,
        metadata: dict
    ):
        """Store patent embedding in ChromaDB"""
        collection = self.chroma_client.get_or_create_collection("patents")
        
        text_to_embed = f"{title} {abstract}"
        embedding = await self.generate_embedding(text_to_embed)
        
        collection.add(
            embeddings=[embedding],
            documents=[text_to_embed],
            metadatas=[metadata],
            ids=[patent_id]
        )

    async def store_product_embedding(
        self,
        product_id: str,
        name: str,
        features: str,
        metadata: dict
    ):
        """Store product embedding in ChromaDB"""
        collection = self.chroma_client.get_or_create_collection("products")
        
        text_to_embed = f"{name} {features}"
        embedding = await self.generate_embedding(text_to_embed)
        
        collection.add(
            embeddings=[embedding],
            documents=[text_to_embed],
            metadatas=[metadata],
            ids=[product_id]
        )

    async def store_idea_embedding(
        self,
        idea_id: str,
        title: str,
        description: str,
        metadata: dict
    ):
        """Store idea embedding in ChromaDB"""
        collection = self.chroma_client.get_or_create_collection("ideas")
        
        text_to_embed = f"{title} {description}"
        embedding = await self.generate_embedding(text_to_embed)
        
        collection.add(
            embeddings=[embedding],
            documents=[text_to_embed],
            metadatas=[metadata],
            ids=[idea_id]
        )
