"""
Dependency utilities for FastAPI routes.

This module provides dependency injection helpers, primarily the asynchronous
database session dependency used across route handlers.
"""

from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from mvp.db import AsyncSessionLocal


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency that provides an asynchronous SQLAlchemy database session.

    Yields:
        AsyncSession: An active SQLAlchemy async session to be used by route handlers.

    Ensures:
        The session is automatically closed once the request is complete.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
