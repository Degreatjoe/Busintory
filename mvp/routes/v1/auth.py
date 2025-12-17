"""
Authentication API Routes

This module defines all authentication-related HTTP endpoints, including:
- Email/password signup and login
- OAuth provider login (Google, GitHub, etc.)
- Token generation

All handlers use asynchronous service classes for user verification,
password hashing, token creation, and optional OAuth account linking.

Dependencies:
    - Async SQLAlchemy DB session (get_db)
    - AuthService for standard login/signup
    - OAuthService for third-party OAuth authentication
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordRequestForm

from mvp.dependencies import get_db
from mvp.schemas.auth import OAuthLogin, TokenResponse
from mvp.schemas.user import UserCreate, UserOut
from mvp.services.auth_service import AuthService
from mvp.services.oauth_service import OAuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])

# Service instances (stateless services = safe for reuse)
auth_service = AuthService()
oauth_service = OAuthService()


@router.post("/signup", response_model=UserOut)
async def signup(
    user: UserCreate,
    db: AsyncSession = Depends(get_db),
):
    """
    Register a new user using email and password authentication.

    Args:
        user (UserCreate): User registration payload including
                           email, full name, and password.
        db (AsyncSession): Dependency-injected async database session.

    Returns:
        UserOut: Public-safe user information after successful registration.

    Notes:
        - The password is hashed using bcrypt.
        - Duplicate email registration results in an HTTP 400 error.
    """
    return await auth_service.signup(
        db,
        email=user.email,
        password=user.password,
        full_name=user.full_name,
    )


@router.post("/login", response_model=TokenResponse)
async def login(
    form: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
):
    """
    Authenticate a user using email and password and issue an access token.

    Args:
        form (OAuth2PasswordRequestForm): Standard OAuth2 form containing
                                          'username' (email) and 'password'.
        db (AsyncSession): Dependency-injected async database session.

    Returns:
        TokenResponse: Contains JWT access token and token type.

    Notes:
        - Returns HTTP 401 if credentials are invalid.
        - Token is typically a signed JWT with user ID embedded.
    """
    return await auth_service.login(
        db,
        email=form.username,
        password=form.password,
    )


@router.post("/oauth-login", response_model=TokenResponse)
async def oauth_login(
    data: OAuthLogin,
    db: AsyncSession = Depends(get_db),
):
    """
    Log in or register a user via an external OAuth provider.

    Args:
        data (OAuthLogin): OAuth payload containing:
            - provider (str): OAuth provider name (e.g., "google").
            - access_token (str): Token received from provider.
        db (AsyncSession): Dependency-injected DB session.

    Returns:
        TokenResponse: JWT access token for the authenticated user.

    Workflow:
        1. Validate OAuth token with the provider.
        2. Retrieve or create local user account.
        3. Issue JWT for API authentication.

    Notes:
        - This endpoint handles new user creation automatically.
        - Errors from the OAuth provider or mismatched tokens will
          result in HTTP 400 or 401 errors.
    """
    return await oauth_service.login_or_signup(db, data)
