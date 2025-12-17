from typing import Optional, List
from mvp.repositories.inventory_repo import InventoryRepository
from mvp.models.inventory import InventoryItem
from mvp.services.base import BaseService


class InventoryService(BaseService[InventoryItem]):
    """
    Business logic layer for Inventory items.
    """

    def __init__(self, repository: InventoryRepository):
        super().__init__(repository)

    async def get_item_by_sku(self, sku: str) -> Optional[InventoryItem]:
        """
        Retrieve an inventory item by SKU.

        Args:
            sku (str): The product's SKU.

        Returns:
            Optional[InventoryItem]: Matching item or None.
        """
        return await self.repository.get_by_sku(sku)

    async def get_items_by_store(self, store_id: int) -> List[InventoryItem]:
        """
        Retrieve inventory items for a specific store.

        Args:
            store_id (int): The store ID.

        Returns:
            List[InventoryItem]: List of items.
        """
        return await self.repository.get_by_store(store_id)
