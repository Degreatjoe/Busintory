from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional
from mvp.models.inventory import InventoryItem
from mvp.repositories.base import BaseRepository


class InventoryRepository(BaseRepository[InventoryItem]):
    """
    Repository handling database operations for InventoryItem models.
    
    Extends:
        BaseRepository[InventoryItem]
    """

    def __init__(self, db: AsyncSession):
        """
        Initialize the repository.

        Args:
            db (AsyncSession): The asynchronous SQLAlchemy session.
        """
        super().__init__(InventoryItem, db)

    async def get_by_sku(self, sku: str) -> Optional[InventoryItem]:
        """
        Retrieve an inventory item by its SKU.

        Args:
            sku (str): The Stock Keeping Unit identifier.

        Returns:
            Optional[InventoryItem]: The matching item or None.
        """
        stmt = select(InventoryItem).where(InventoryItem.sku == sku)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_store(self, store_id: int) -> List[InventoryItem]:
        """
        Retrieve inventory items belonging to a specific store.

        Args:
            store_id (int): The ID of the store.

        Returns:
            List[InventoryItem]: List of associated inventory items.
        """
        stmt = select(InventoryItem).where(InventoryItem.store_id == store_id)
        result = await self.db.execute(stmt)
        return result.scalars().all()
