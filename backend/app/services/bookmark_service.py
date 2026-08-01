from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from app.repositories.base import BaseRepository
from app.models.bookmark import Bookmark
from app.models.patent import Patent
from app.models.product import Product


class BookmarkService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.bookmark_repo = BaseRepository(Bookmark, None, None)

    async def get_user_bookmarks(
        self,
        user_id: str,
        type: Optional[str] = None,
        page: int = 1,
        limit: int = 20
    ) -> dict:
        from sqlalchemy import select, func
        
        query = select(Bookmark).where(Bookmark.user_id == user_id)
        
        if type:
            if type == "patent":
                query = query.where(Bookmark.patent_id.isnot(None))
            elif type == "product":
                query = query.where(Bookmark.product_id.isnot(None))
        
        # Get total count
        count_query = select(func.count()).select_from(query.subquery())
        total_result = await self.db.execute(count_query)
        total = total_result.scalar()
        
        # Get paginated results
        query = query.order_by(Bookmark.created_at.desc()).offset((page - 1) * limit).limit(limit)
        result = await self.db.execute(query)
        bookmarks = result.scalars().all()
        
        items = []
        for bookmark in bookmarks:
            item = {
                "id": bookmark.id,
                "type": "patent" if bookmark.patent_id else "product",
                "created_at": bookmark.created_at
            }
            
            if bookmark.patent_id:
                patent = await self.db.execute(select(Patent).where(Patent.id == bookmark.patent_id))
                patent_obj = patent.scalar_one_or_none()
                if patent_obj:
                    item["patent"] = {
                        "id": patent_obj.id,
                        "patent_number": patent_obj.patent_number,
                        "title": patent_obj.title,
                        "similarity_score": None  # Would need to calculate
                    }
            
            if bookmark.product_id:
                product = await self.db.execute(select(Product).where(Product.id == bookmark.product_id))
                product_obj = product.scalar_one_or_none()
                if product_obj:
                    item["product"] = {
                        "id": product_obj.id,
                        "name": product_obj.name,
                        "similarity_score": None
                    }
            
            items.append(item)
        
        return {
            "items": items,
            "total": total,
            "page": page,
            "limit": limit,
            "pages": (total + limit - 1) // limit
        }

    async def add_bookmark(
        self,
        user_id: str,
        patent_id: Optional[str] = None,
        product_id: Optional[str] = None
    ) -> dict:
        if not patent_id and not product_id:
            raise ValueError("Either patent_id or product_id must be provided")
        
        bookmark = Bookmark(
            user_id=user_id,
            patent_id=patent_id,
            product_id=product_id
        )
        self.db.add(bookmark)
        await self.db.commit()
        await self.db.refresh(bookmark)
        
        return {
            "id": bookmark.id,
            "patent_id": patent_id,
            "product_id": product_id,
            "created_at": bookmark.created_at
        }

    async def remove_bookmark(self, bookmark_id: str, user_id: str):
        bookmark = await self.bookmark_repo.get_by_id(self.db, bookmark_id)
        if not bookmark or bookmark.user_id != user_id:
            raise ValueError("Bookmark not found")
        
        await self.bookmark_repo.delete(self.db, bookmark_id)
