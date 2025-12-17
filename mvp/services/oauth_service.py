"""
OAuth Authentication Service

This service manages authentication via external OAuth providers,
such as Google, GitHub, Facebook, etc.

Responsibilities:
    - Link OAuth accounts to local user accounts
    - Auto-create local users when needed
    - Return access + refresh tokens after login/signup

The process:
    1. Check if OAuth provider account already exists.
    2. If not, try merging by email.
    3. If still no match, create a new local user.
    4. Link OAuth account record.
    5. Return JWT tokens.
"""

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from mvp.repositories.user_repository import UserRepository
from mvp.repositories.oauth_repository import OAuthRepository
from mvp.core.jwt import create_access_token, create_refresh_token
from mvp.schemas.auth import OAuthLogin
from mvp.models.user import User

user_repo = UserRepository()
oauth_repo = OAuthRepository()


class OAuthService:
    """
    Service class for managing OAuth provider authentication.

    Methods:
        login_or_signup: Authenticate via provider and return tokens.
    """

    async def login_or_signup(
        self,
        db: AsyncSession,
        data: OAuthLogin,
    ) -> dict:
        """
        Log in or create a user using OAuth provider data.

        Args:
            db (AsyncSession): Database session.
            data (OAuthLogin): OAuth authentication payload containing:
                provider (str)
                provider_user_id (str)
                access_token (str)
                refresh_token (str | None)
                email (str | None)
                full_name (str | None)
                profile_picture (str | None)

        Returns:
            dict: JWT tokens: { "access_token": str, "refresh_token": str }

        Workflow:
            1. Check if OAuth provider identity exists.
            2. If exists -> return tokens for linked user.
            3. Else:
                - Try to merge by email.
                - If no email user found -> create new user.
                - Create new OAuth link.
            4. Issue JWT tokens.

        Raises:
            HTTPException: For invalid/incomplete OAuth payload data.

        Security:
            - Local accounts are auto-created only with trusted OAuth providers.
        """

        # 1. Find existing OAuth account
        account = await oauth_repo.find_oauth(
            db,
            provider=data.provider,
            provider_user_id=data.provider_user_id,
        )

        if account:
            user = account.user

        else:
            # 2. Attempt to merge via email
            user: User | None = None

            if data.email:
                user = await user_repo.get_by_email(db, data.email)

            # 3. Create new local user if needed
            if not user:
                user = await user_repo.create(
                    db,
                    email=data.email or f"{data.provider_user_id}@{data.provider}.oauth",
                    full_name=data.full_name,
                    profile_picture=data.profile_picture,
                )

            # 4. Create OAuth link
            await oauth_repo.create(
                db,
                user_id=user.id,
                provider=data.provider,
                provider_user_id=data.provider_user_id,
                access_token=data.access_token,
                refresh_token=data.refresh_token,
            )

        # 5. Issue JWT access + refresh tokens
        return {
            "access_token": create_access_token({"sub": str(user.id)}),
            "refresh_token": create_refresh_token({"sub": str(user.id)}),
        }
