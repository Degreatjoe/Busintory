from typing import Optional, List
from mvp.repositories.product_repo import ProductRepository
from mvp.models.product import Product
from mvp.services.base import BaseService


class ProductService(BaseService[Product]):
    """
    Business logic layer for Product entities.
    """

    def __init__(self, repository: ProductRepository):
        super().__init__(repository)

    async def get_product_by_name(self, name: str) -> Optional[Product]:
        """
        Retrieve a product by its name.

        Args:
            name (str): The product name.

        Returns:
            Optional[Product]: Matching product or None.
        """
        return await self.repository.get_by_name(name)

    async def get_products_by_category(self, category: str) -> List[Product]:
        """
        Retrieve all products in a category.

        Args:
            category (str): The category name.

        Returns:
            List[Product]: List of matching products.
        """
        return await self.repository.get_by_category(category)
