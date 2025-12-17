from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class InventoryBase(BaseModel):
    """
    Base schema representing common inventory item fields.

    Attributes:
        name (str): Name of the inventory item.
        description (str | None): Item description.
        category (str | None): Item category.
        brand (str | None): Item brand.
        sku (str): Unique SKU identifier.
        quantity (int): Quantity available in stock.
        location (str | None): Physical shelf or storage location.
        supplier (str | None): Supplier of the item.
        cost_price (float | None): Purchase cost of the item.
        retail_price (float | None): Selling price.
        reorder_level (int | None): Minimum quantity before reordering.
        store_id (int): ID of the store owning this stock.
    """

    name: str
    description: Optional[str] = None
    category: Optional[str] = None
    brand: Optional[str] = None
    sku: str
    quantity: int = 0
    location: Optional[str] = None
    supplier: Optional[str] = None
    cost_price: Optional[float] = None
    retail_price: Optional[float] = None
    reorder_level: Optional[int] = None
    store_id: int


class InventoryCreate(InventoryBase):
    """
    Schema for creating a new inventory item.
    """
    pass


class InventoryUpdate(BaseModel):
    """
    Schema for updating an inventory item.

    All fields are optional.
    """

    name: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    brand: Optional[str] = None
    sku: Optional[str] = None
    quantity: Optional[int] = None
    location: Optional[str] = None
    supplier: Optional[str] = None
    cost_price: Optional[float] = None
    retail_price: Optional[float] = None
    reorder_level: Optional[int] = None
    store_id: Optional[int] = None


class InventoryResponse(InventoryBase):
    """
    Response schema representing an inventory item returned to the client.

    Attributes:
        id (int): Unique identifier.
        created_at (datetime): Timestamp of creation.
        updated_at (datetime | None): Last update timestamp.
    """

    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = {
        "from_attributes": True
    }
