"""
Repository for managing OAuth accounts linked to local users.

Handles asynchronous queries for:
    - Finding existing OAuth accounts
    - Creating new OAuth account records
"""

from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from mvp.models.user import UserOAuthAccount


class OAuthRepository:
    """
    Repository class for OAuth account linking.

    Methods:
        find_oauth: Retrieve an OAuth account by provider and provider_user_id.
        create: Create a new OAuth account record.
    """

    async def find_oauth(
        self, db: AsyncSession, provider: str, provider_user_id: str
    ) -> UserOAuthAccount | None:
        """
        Retrieve an OAuth account by provider and provider-specific user ID.

        Args:
            db (AsyncSession): Async database session.
            provider (str): Name of OAuth provider (e.g., "google").
            provider_user_id (str): User ID from the OAuth provider.

        Returns:
            UserOAuthAccount | None: Linked OAuth account if exists, otherwise None.
        """
        result = await db.execute(
            select(UserOAuthAccount).where(
                UserOAuthAccount.provider == provider,
                UserOAuthAccount.provider_user_id == provider_user_id,
            )
        )
        return result.scalars().first()

    async def create(self, db: AsyncSession, **kwargs) -> UserOAuthAccount:
        """
        Create a new OAuth account record linked to a user.

        Args:
            db (AsyncSession): Async database session.
            **kwargs: Fields for UserOAuthAccount model (e.g., user_id, provider, provider_user_id, access_token).

        Returns:
            UserOAuthAccount: Newly created OAuth account (not yet committed).

        Notes:
            - Call `await db.commit()` after creation to persist changes.
            - `await db.flush()` ensures immediate generation of primary keys.
        """
        account = UserOAuthAccount(**kwargs)
        db.add(account)
        await db.flush()
        return account
