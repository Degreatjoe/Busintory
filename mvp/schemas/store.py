from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class StoreBase(BaseModel):
    """
    Base schema containing shared Store fields.

    Attributes:
        name (str): Name of the store.
        location (str | None): Physical location of the store.
        manager (str | None): Name of the store manager.
        contact_number (str | None): Store contact phone number.
        email (str | None): Email address of the store.
        opening_hours (str | None): Business hours of the store.
    """

    name: str
    location: Optional[str] = None
    manager: Optional[str] = None
    contact_number: Optional[str] = None
    email: Optional[str] = None
    opening_hours: Optional[str] = None


class StoreCreate(StoreBase):
    """
    Schema for creating a new store.
    """
    pass


class StoreUpdate(BaseModel):
    """
    Schema for updating an existing store.

    All fields are optional to allow partial updates.
    """

    name: Optional[str] = None
    location: Optional[str] = None
    manager: Optional[str] = None
    contact_number: Optional[str] = None
    email: Optional[str] = None
    opening_hours: Optional[str] = None


class StoreResponse(StoreBase):
    """
    Response schema representing a store record returned to the client.

    Attributes:
        id (int): Unique identifier of the store.
        created_at (datetime): Record creation timestamp.
        updated_at (datetime | None): Last update timestamp.
    """

    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = {
        "from_attributes": True
    }
