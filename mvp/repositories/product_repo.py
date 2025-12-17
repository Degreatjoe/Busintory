from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional
from mvp.models.product import Product
from mvp.repositories.base import BaseRepository


class ProductRepository(BaseRepository[Product]):
    """
    Repository for handling database operations related to Product entities.
    """

    def __init__(self, db: AsyncSession):
        super().__init__(Product, db)

    async def get_by_name(self, name: str) -> Optional[Product]:
        """
        Retrieve a product by name.

        Args:
            name (str): The product name.

        Returns:
            Optional[Product]: Matching product or None.
        """
        stmt = select(Product).where(Product.name == name)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_category(self, category: str) -> List[Product]:
        """
        Retrieve products filtered by category.

        Args:
            category (str): The product category.

        Returns:
            List[Product]: A list of matching products.
        """
        stmt = select(Product).where(Product.category == category)
        result = await self.db.execute(stmt)
        return result.scalars().all()
