import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from mvp.models.basemodel import Base
from mvp.repositories.store_repo import StoreRepository
from mvp.repositories.product_repo import ProductRepository
from mvp.repositories.inventory_repo import InventoryRepository
from fastapi.testclient import TestClient
from main import app
from mvp.models.store import Store
from mvp.models.product import Product
from mvp.models.inventory import InventoryItem

# -----------------------------
# In-memory SQLite for testing
# -----------------------------
TEST_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(TEST_DATABASE_URL, echo=False, future=True)
TestingSessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# Create all tables
Base.metadata.create_all(bind=engine)

@pytest.fixture(scope="function")
def db_session():
    """
    Provides a SQLAlchemy session for testing.

    Rolls back after each test function.
    """
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.rollback()
        session.close()

@pytest.fixture
def store_repo(db_session):
    """Store repository fixture."""
    return StoreRepository(db_session)

@pytest.fixture
def product_repo(db_session):
    """Product repository fixture."""
    return ProductRepository(db_session)

@pytest.fixture
def inventory_repo(db_session):
    """Inventory repository fixture."""
    return InventoryRepository(db_session)

@pytest.fixture(scope="function")
def client(db_session):
    """
    Provides a TestClient wired to use the test DB session.
    """

    # Override FastAPI's get_db dependency
    def override_get_db():
        try:
            yield db_session
        finally:
            db_session.rollback()


    with TestClient(app) as c:
        yield c

    app.dependency_overrides.clear()
