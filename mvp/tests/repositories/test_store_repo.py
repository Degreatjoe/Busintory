from mvp.models.store import Store

def test_create_store(store_repo):
    """Test creating a new store."""
    store = Store(name="Test Store", location="Lagos")
    created = store_repo.create(store)
    assert created.id is not None
    assert created.name == "Test Store"

def test_get_store(store_repo):
    """Test retrieving a store by ID."""
    store = Store(name="Retrieve Store")
    store_repo.create(store)
    retrieved = store_repo.get(store.id)
    assert retrieved.name == "Retrieve Store"

def test_get_all_stores(store_repo):
    """Test retrieving all stores."""
    store_repo.create(Store(name="S1"))
    store_repo.create(Store(name="S2"))
    stores = store_repo.get_all()
    assert len(stores) >= 2

def test_update_store(store_repo):
    """Test updating a store."""
    store = Store(name="Old Name")
    store_repo.create(store)
    store.name = "New Name"
    updated = store_repo.update(store)
    assert updated.name == "New Name"

def test_delete_store(store_repo):
    """Test deleting a store."""
    store = Store(name="Delete Store")
    store_repo.create(store)
    store_repo.delete(store)
    assert store_repo.get(store.id) is None
