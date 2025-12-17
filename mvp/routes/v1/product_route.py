"""
Product API Routes

This module contains asynchronous REST endpoints for managing products, including
CRUD operations and category/name-based retrieval.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from mvp.dependencies import get_db
from mvp.models.product import Product
from mvp.repositories.product_repo import ProductRepository
from mvp.services.product_service import ProductService
from mvp.schemas.product import ProductCreate, ProductUpdate, ProductResponse

router = APIRouter(prefix="/products", tags=["Products"])


async def get_product_service(db: AsyncSession = Depends(get_db)) -> ProductService:
    """Return a ProductService instance."""
    return ProductService(ProductRepository(db))


@router.post("/", response_model=ProductResponse)
async def create_product(
    product: ProductCreate,
    service: ProductService = Depends(get_product_service),
):
    """Create a new product record."""
    obj = Product(**product.model_dump())
    return await service.create(obj)


@router.get("/", response_model=List[ProductResponse])
async def list_products(
    skip: int = 0, 
    limit: int = 100,
    service: ProductService = Depends(get_product_service),
):
    """Retrieve a paginated list of products."""
    return await service.get_all(skip=skip, limit=limit)


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: int,
    service: ProductService = Depends(get_product_service),
):
    """Fetch a product by its ID."""
    product = await service.get(product_id)
    if not product:
        raise HTTPException(404, "Product not found")
    return product


@router.put("/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: int,
    data: ProductUpdate,
    service: ProductService = Depends(get_product_service),
):
    """Update product details."""
    product = await service.get(product_id)
    if not product:
        raise HTTPException(404, "Product not found")

    for field, value in data.model_dump().items():
        setattr(product, field, value)

    return await service.update(product)


@router.delete("/{product_id}", response_model=dict)
async def delete_product(
    product_id: int,
    service: ProductService = Depends(get_product_service),
):
    """Delete a product from the database."""
    product = await service.get(product_id)
    if not product:
        raise HTTPException(404, "Product not found")

    await service.delete(product)
    return {"detail": "Product deleted successfully"}

@router.get("/by-name/{name}", response_model=ProductResponse)
async def get_product_by_name(
    name: str,
    service: ProductService = Depends(get_product_service),
):
    """Retrieve a product by its name."""
    product = await service.get_product_by_name(name)
    if not product:
        raise HTTPException(404, "Product not found")
    return product