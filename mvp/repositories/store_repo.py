from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional
from mvp.models.store import Store
from mvp.repositories.base import BaseRepository


class StoreRepository(BaseRepository[Store]):
    """
    Repository for CRUD and custom operations on Store models.
    """

    def __init__(self, db: AsyncSession):
        super().__init__(Store, db)

    async def get_by_name(self, name: str) -> Optional[Store]:
        """
        Retrieve a store by name.

        Args:
            name (str): The store name.

        Returns:
            Optional[Store]: Matching store or None.
        """
        stmt = select(Store).where(Store.name == name)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_location(self, location: str) -> List[Store]:
        """
        Retrieve all stores in a specific location.

        Args:
            location (str): The city or region name.

        Returns:
            List[Store]: List of stores located there.
        """
        stmt = select(Store).where(Store.location == location)
        result = await self.db.execute(stmt)
        return result.scalars().all()
