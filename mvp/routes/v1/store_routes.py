"""
Store API Routes

Asynchronous REST endpoints for creating, reading, updating, and deleting store
records. Supports location-based lookup and name-based queries.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from mvp.dependencies import get_db
from mvp.models.store import Store
from mvp.repositories.store_repo import StoreRepository
from mvp.services.store_service import StoreService
from mvp.schemas.store import StoreCreate, StoreUpdate, StoreResponse

router = APIRouter(prefix="/stores", tags=["Stores"])


async def get_store_service(db: AsyncSession = Depends(get_db)) -> StoreService:
    """Return a StoreService instance."""
    return StoreService(StoreRepository(db))


@router.post("/", response_model=StoreResponse)
async def create_store(
    store: StoreCreate,
    service: StoreService = Depends(get_store_service),
):
    """Create a new store."""
    obj = Store(**store.model_dump())
    return await service.create(obj)


@router.get("/", response_model=List[StoreResponse])
async def list_stores(
    skip: int = 0,
    limit: int = 100,
    service: StoreService = Depends(get_store_service),
):
    """Retrieve all stores."""
    return await service.get_all(skip=skip, limit=limit)


@router.get("/{store_id}", response_model=StoreResponse)
async def get_store(
    store_id: int,
    service: StoreService = Depends(get_store_service),
):
    """Retrieve a single store by ID."""
    store = await service.get(store_id)
    if not store:
        raise HTTPException(404, "Store not found")
    return store


@router.put("/{store_id}", response_model=StoreResponse)
async def update_store(
    store_id: int,
    data: StoreUpdate,
    service: StoreService = Depends(get_store_service),
):
    """Update store information."""
    store = await service.get(store_id)
    if not store:
        raise HTTPException(404, "Store not found")

    for field, value in data.model_dump().items():
        setattr(store, field, value)

    return await service.update(store)


@router.delete("/{store_id}", response_model=dict)
async def delete_store(
    store_id: int,
    service: StoreService = Depends(get_store_service),
):
    """Delete a store record."""
    store = await service.get(store_id)
    if not store:
        raise HTTPException(404, "Store not found")

    await service.delete(store)
    return {"detail": "Store deleted successfully"}


@router.get("/by-name/{name}", response_model=StoreResponse)
async def get_store_by_name(
    name: str,
    service: StoreService = Depends(get_store_service),
):
    """Retrieve a store by its name."""
    store = await service.get_store_by_name(name)
    if not store:
        raise HTTPException(404, "Store not found")
    return store


@router.get("/by-location/{location}", response_model=List[StoreResponse])
async def get_stores_by_location(
    location: str,
    service: StoreService = Depends(get_store_service),
):
    """Retrieve stores by their location."""
    stores = await service.get_stores_by_location(location)
    if not stores:
        raise HTTPException(404, "No stores found in this location")
    return stores
