"""
Repository for performing CRUD operations on User model.

Handles asynchronous database queries for:
    - Retrieving users by email or ID
    - Creating new users

Uses AsyncSession from SQLAlchemy 1.4+ async API.
"""

from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from mvp.models.user import User


class UserRepository:
    """
    Repository class for User model.

    Methods:
        get_by_email: Retrieve a user by email.
        get_by_id: Retrieve a user by primary key.
        create: Create a new user instance.
    """

    async def get_by_email(self, db: AsyncSession, email: str) -> User | None:
        """
        Retrieve a user by their email address.

        Args:
            db (AsyncSession): Asynchronous SQLAlchemy session.
            email (str): User email to search for.

        Returns:
            User | None: User instance if found, otherwise None.

        Example:
            user = await user_repo.get_by_email(db, "alice@example.com")
        """
        result = await db.execute(select(User).where(User.email == email))
        return result.scalars().first()

    async def get_by_id(self, db: AsyncSession, user_id: int) -> User | None:
        """
        Retrieve a user by their primary key (ID).

        Args:
            db (AsyncSession): Asynchronous SQLAlchemy session.
            user_id (int): User ID to search for.

        Returns:
            User | None: User instance if found, otherwise None.
        """
        result = await db.execute(select(User).where(User.id == user_id))
        return result.scalars().first()

    async def create(self, db: AsyncSession, **kwargs) -> User:
        """
        Create a new user in the database.

        Args:
            db (AsyncSession): Asynchronous SQLAlchemy session.
            **kwargs: Fields for the User model (e.g., email, full_name, hashed_password).

        Returns:
            User: The newly created user instance (not yet committed).

        Notes:
            - Call `await db.commit()` after creation to persist changes.
            - `await db.flush()` ensures the object gets an ID immediately.
        """
        user = User(**kwargs)
        db.add(user)
        await db.flush()
        return user
