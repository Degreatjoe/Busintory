from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ProductBase(BaseModel):
    """
    Base schema representing common product fields.

    Attributes:
        name (str): Name of the product.
        description (str | None): Product description.
        category (str | None): Product category.
        brand (str | None): Product brand.
        cost_price (float | None): Cost price of the product.
    """

    name: str
    description: Optional[str] = None
    category: Optional[str] = None
    brand: Optional[str] = None
    cost_price: Optional[float] = None


class ProductCreate(ProductBase):
    """
    Schema for creating a new product.
    """
    pass


class ProductUpdate(BaseModel):
    """
    Schema for updating an existing product.

    All fields are optional.
    """

    name: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    brand: Optional[str] = None
    cost_price: Optional[float] = None


class ProductResponse(ProductBase):
    """
    Response schema representing a product returned to the client.

    Attributes:
        id (int): Unique identifier of the product.
        created_at (datetime): When the product was created.
        updated_at (datetime | None): Last update timestamp.
    """

    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = {
        "from_attributes": True
    }
