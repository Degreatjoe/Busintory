from typing import TypeVar, Generic, List, Optional
from mvp.models.basemodel import BaseModel
from mvp.repositories.base import BaseRepository

T = TypeVar("T", bound=BaseModel)


class BaseService(Generic[T]):
    """
    Generic asynchronous service layer implementing basic CRUD operations.

    This service wraps a repository and provides a clean, testable interface
    for business logic to interact with the database.
    """

    def __init__(self, repository: BaseRepository[T]):
        """
        Initialize the service.

        Args:
            repository (BaseRepository[T]): The repository handling database access.
        """
        self.repository = repository

    async def get(self, id: int) -> Optional[T]:
        """
        Retrieve a record by ID.

        Args:
            id (int): The primary key.

        Returns:
            Optional[T]: The model instance or None.
        """
        return await self.repository.get(id)

    async def get_all(self, skip: int = 0, limit: int = 100) -> List[T]:
        """
        Retrieve a paginated list of records.

        Args:
            skip (int): Records to skip.
            limit (int): Max records to return.

        Returns:
            List[T]: List of model instances.
        """
        return await self.repository.get_all(skip=skip, limit=limit)

    async def create(self, obj: T) -> T:
        """
        Create a new record.

        Args:
            obj (T): The model instance.

        Returns:
            T: The created instance.
        """
        return await self.repository.create(obj)

    async def update(self, obj: T) -> T:
        """
        Update an existing record.

        Args:
            obj (T): Updated instance.

        Returns:
            T: The updated model instance.
        """
        return await self.repository.update(obj)

    async def delete(self, obj: T) -> None:
        """
        Delete a record.

        Args:
            obj (T): The instance to delete.
        """
        await self.repository.delete(obj)
