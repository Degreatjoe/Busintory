from typing import Type, TypeVar, Generic, List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from mvp.models.basemodel import BaseModel

T = TypeVar("T", bound=BaseModel)


class BaseRepository(Generic[T]):
    """
    A generic asynchronous repository providing CRUD operations for SQLAlchemy ORM models.

    This class abstracts away common database operations, allowing all child repositories
    to inherit consistent behavior for interacting with the database.

    Attributes:
        model_class (Type[T]): The SQLAlchemy ORM model this repository manages.
        db (AsyncSession): The async SQLAlchemy session used for database interaction.
    """

    def __init__(self, model_class: Type[T], db: AsyncSession):
        """
        Initialize the repository.

        Args:
            model_class (Type[T]): The SQLAlchemy model this repository interacts with.
            db (AsyncSession): An asynchronous SQLAlchemy session instance.
        """
        self.model_class = model_class
        self.db = db

    async def get(self, id: int) -> Optional[T]:
        """
        Retrieve a record by its primary key.

        Args:
            id (int): The primary key of the record.

        Returns:
            Optional[T]: The retrieved model instance or None if not found.
        """
        stmt = select(self.model_class).where(self.model_class.id == id)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self, skip: int = 0, limit: int = 100) -> List[T]:
        """
        Retrieve multiple records with pagination support.

        Args:
            skip (int): Number of records to skip.
            limit (int): Maximum number of records to return.

        Returns:
            List[T]: A list of model instances.
        """
        stmt = select(self.model_class).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return result.scalars().all()

    async def create(self, obj: T) -> T:
        """
        Persist a new model instance to the database.

        Args:
            obj (T): The model instance to insert.

        Returns:
            T: The newly created and refreshed model instance.
        """
        self.db.add(obj)
        try:
            await self.db.commit()
            await self.db.refresh(obj)
            return obj
        except Exception:
            await self.db.rollback()
            raise

    async def update(self, obj: T) -> T:
        """
        Commit changes made to a model instance.

        Args:
            obj (T): The updated model instance.

        Returns:
            T: The updated and refreshed model instance.
        """
        try:
            await self.db.commit()
            await self.db.refresh(obj)
            return obj
        except Exception:
            await self.db.rollback()
            raise

    async def delete(self, obj: T) -> None:
        """
        Delete a record from the database.

        Args:
            obj (T): The model instance to delete.
        """
        try:
            await self.db.delete(obj)
            await self.db.commit()
        except Exception:
            await self.db.rollback()
            raise
