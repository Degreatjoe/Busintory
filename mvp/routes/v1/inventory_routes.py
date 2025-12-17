"""
Inventory API Routes

This module exposes REST endpoints for managing inventory items including
creation, retrieval, update, and deletion. All database interactions use
asynchronous services and repositories.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from mvp.dependencies import get_db
from mvp.models.inventory import InventoryItem
from mvp.repositories.inventory_repo import InventoryRepository
from mvp.services.inventory_service import InventoryService
from mvp.schemas.inventory import InventoryCreate, InventoryUpdate, InventoryResponse

router = APIRouter(prefix="/inventory", tags=["Inventory"])


async def get_inventory_service(db: AsyncSession = Depends(get_db)) -> InventoryService:
    """
    Dependency that constructs and returns an InventoryService instance.

    Args:
        db (AsyncSession): Database session from dependency injection.

    Returns:
        InventoryService: A service for performing inventory operations.
    """
    return InventoryService(InventoryRepository(db))


@router.post("/", response_model=InventoryResponse)
async def create_inventory_item(
    item: InventoryCreate,
    service: InventoryService = Depends(get_inventory_service),
):
    """
    Create a new inventory item.

    Args:
        item (InventoryCreate): The incoming inventory item data.
        service (InventoryService): Service handling business logic.

    Returns:
        InventoryResponse: The newly created inventory item.
    """
    obj = InventoryItem(**item.model_dump())
    return await service.create(obj)


@router.get("/", response_model=List[InventoryResponse])
async def list_inventory(
    skip: int = 0,
    limit: int = 100,
    service: InventoryService = Depends(get_inventory_service),
):
    """
    Retrieve a paginated list of inventory items.

    Args:
        skip (int): Records to skip.
        limit (int): Max number of items to return.

    Returns:
        List[InventoryResponse]: List of inventory items.
    """
    return await service.get_all(skip=skip, limit=limit)


@router.get("/{item_id}", response_model=InventoryResponse)
async def get_inventory_item(
    item_id: int, 
    service: InventoryService = Depends(get_inventory_service)
):
    """
    Retrieve a single inventory item by ID.

    Args:
        item_id (int): The inventory item's primary key.

    Returns:
        InventoryResponse: The matching item.

    Raises:
        HTTPException: If item is not found.
    """
    item = await service.get(item_id)
    if not item:
        raise HTTPException(404, "Inventory item not found")
    return item


@router.put("/{item_id}", response_model=InventoryResponse)
async def update_inventory_item(
    item_id: int,
    item_data: InventoryUpdate,
    service: InventoryService = Depends(get_inventory_service),
):
    """
    Update an existing inventory item.

    Args:
        item_id (int): The ID of the item to update.
        item_data (InventoryUpdate): Updated values.

    Returns:
        InventoryResponse: Updated item data.
    """
    item = await service.get(item_id)
    if not item:
        raise HTTPException(404, "Inventory item not found")

    for field, value in item_data.model_dump().items():
        setattr(item, field, value)

    return await service.update(item)


@router.delete("/{item_id}", response_model=dict)
async def delete_inventory_item(
    item_id: int,
    service: InventoryService = Depends(get_inventory_service),
):
    """
    Delete an inventory item by ID.

    Args:
        item_id (int): The ID of the item to delete.

    Returns:
        dict: Confirmation message.
    """
    item = await service.get(item_id)
    if not item:
        raise HTTPException(404, "Inventory item not found")

    await service.delete(item)
    return {"detail": "Inventory item deleted successfully"}
