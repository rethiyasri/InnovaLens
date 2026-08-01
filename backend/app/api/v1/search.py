from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.api.deps import get_current_user
from app.services.search_service import SearchService
from app.models.user import User

router = APIRouter()


@router.get("/patents")
async def search_patents(
    query: str,
    page: int = 1,
    limit: int = 20,
    min_similarity: float = 50,
    status: str = None,
    owner: str = None,
    year_from: int = None,
    year_to: int = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Search patents with semantic similarity"""
    search_service = SearchService(db)
    return await search_service.search_patents(
        query=query,
        page=page,
        limit=limit,
        min_similarity=min_similarity,
        status=status,
        owner=owner,
        year_from=year_from,
        year_to=year_to
    )


@router.get("/products")
async def search_products(
    query: str,
    page: int = 1,
    limit: int = 20,
    min_similarity: float = 50,
    category: str = None,
    company: str = None,
    year_from: int = None,
    year_to: int = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Search products with semantic similarity"""
    search_service = SearchService(db)
    return await search_service.search_products(
        query=query,
        page=page,
        limit=limit,
        min_similarity=min_similarity,
        category=category,
        company=company,
        year_from=year_from,
        year_to=year_to
    )


@router.get("/similarity")
async def calculate_similarity(
    text1: str,
    text2: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Calculate similarity between two texts"""
    search_service = SearchService(db)
    return await search_service.calculate_similarity(text1, text2)
