from typing import Optional, List
from mvp.repositories.store_repo import StoreRepository
from mvp.models.store import Store
from mvp.services.base import BaseService


class StoreService(BaseService[Store]):
    """
    Business logic layer for Store entities.
    """

    def __init__(self, repository: StoreRepository):
        super().__init__(repository)

    async def get_store_by_name(self, name: str) -> Optional[Store]:
        """
        Retrieve a store by name.

        Args:
            name (str): The store name.

        Returns:
            Optional[Store]: The matching store or None.
        """
        return await self.repository.get_by_name(name)

    async def get_stores_by_location(self, location: str) -> List[Store]:
        """
        Retrieve all stores in a given location.

        Args:
            location (str): The city or regional location.

        Returns:
            List[Store]: A collection of stores.
        """
        return await self.repository.get_by_location(location)
