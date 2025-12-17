"""
Database configuration module for the MVP application.

This module initializes the asynchronous SQLAlchemy engine, session factory,
and provides a function to create database tables. It serves as the foundation
for all database interactions within the application.
"""

import os
import dotenv
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.engine import URL
from mvp.models.basemodel import Base

dotenv.load_dotenv()

# ---------------------------------------------------------------------------
# DATABASE CONFIGURATION
# ---------------------------------------------------------------------------

# Construct an async database URL using environment variables
DATABASE_URL = URL.create(
    "mysql+aiomysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", 3306)),
    database=os.getenv("DB_NAME"),
)

# Initialize the asynchronous SQLAlchemy engine
engine = create_async_engine(
    DATABASE_URL,
    echo=True,     # Logs SQL queries; disable in production
    future=True,   # SQLAlchemy 2.0 style
)

# Create an async session factory
AsyncSessionLocal = async_sessionmaker(
    engine,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)


async def create_tables():
    """
    Create all database tables defined in the SQLAlchemy ORM models.

    This function should typically be called during initial setup or migrations.

    Raises:
        SQLAlchemyError: If table creation fails.
    """
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        print("✅ All tables created successfully.")
    except SQLAlchemyError as e:
        print(f"❌ Error creating tables: {e}")
