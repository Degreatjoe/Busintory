"""
Authentication service for handling email/password registration and login.

This service encapsulates:
- User creation with hashed passwords
- User authentication using secure password verification
- JWT token issuance (access + refresh tokens)

It interacts with:
- UserRepository (database queries)
- Security utilities (hashing, verification)
- JWT utilities (token creation)
"""

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from mvp.repositories.user_repository import UserRepository
from mvp.core.security import hash_password, verify_password
from mvp.core.jwt import create_access_token, create_refresh_token
from mvp.models.user import User

user_repo = UserRepository()


class AuthService:
    """
    Service handling local email/password authentication.

    Methods:
        signup: Create a new user account.
        login: Validate credentials and return JWT tokens.
    """

    async def signup(
        self,
        db: AsyncSession,
        email: str,
        password: str,
        full_name: str | None = None,
    ) -> User:
        """
        Register a new user.

        Args:
            db (AsyncSession): Database session.
            email (str): User's email address (must be unique).
            password (str): Raw user password to be hashed.
            full_name (str | None): Optional full name.

        Returns:
            User: Newly created user instance.

        Raises:
            HTTPException(400): If email is already registered.

        Security:
            - Password is hashed using bcrypt before storage.
        """
        existing_user = await user_repo.get_by_email(db, email)
        if existing_user:
            raise HTTPException(400, "Email already registered")

        user = await user_repo.create(
            db,
            email=email,
            full_name=full_name,
            hashed_password=hash_password(password),
        )

        return user

    async def login(
        self,
        db: AsyncSession,
        email: str,
        password: str,
    ) -> dict:
        """
        Authenticate a user using email and password.

        Args:
            db (AsyncSession): Database session.
            email (str): Email address.
            password (str): Raw password.

        Returns:
            dict: Contains access_token and refresh_token.

        Raises:
            HTTPException(401): If credentials are invalid.

        Notes:
            - Password validation uses secure constant-time comparison.
            - Tokens embed user ID inside the 'sub' claim.
        """
        user = await user_repo.get_by_email(db, email)

        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(401, "Invalid credentials")

        return {
            "access_token": create_access_token({"sub": str(user.id)}),
            "refresh_token": create_refresh_token({"sub": str(user.id)}),
        }
