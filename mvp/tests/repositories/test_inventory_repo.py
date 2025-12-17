from mvp.models.inventory import InventoryItem

def test_create_inventory(inventory_repo):
    """Test creating a new inventory item."""
    item = InventoryItem(name="Item A", sku="SKU123", quantity=10, store_id=1)
    created = inventory_repo.create(item)
    assert created.id is not None
    assert created.sku == "SKU123"

def test_get_inventory_by_sku(inventory_repo):
    """Test retrieving inventory item by SKU."""
    item = InventoryItem(name="Item B", sku="SKU456", quantity=5, store_id=1)
    inventory_repo.create(item)
    retrieved = inventory_repo.get_by_sku("SKU456")
    assert retrieved.name == "Item B"

def test_get_inventory_by_store(inventory_repo):
    """Test retrieving inventory items for a store."""
    inventory_repo.create(InventoryItem(name="Item1", sku="S1", quantity=5, store_id=2))
    inventory_repo.create(InventoryItem(name="Item2", sku="S2", quantity=8, store_id=2))
    items = inventory_repo.get_by_store(2)
    assert len(items) == 2

def test_update_inventory(inventory_repo):
    """Test updating an inventory item."""
    item = InventoryItem(name="Item C", sku="SKU789", quantity=15, store_id=1)
    inventory_repo.create(item)
    item.quantity = 20
    updated = inventory_repo.update(item)
    assert updated.quantity == 20

def test_delete_inventory(inventory_repo):
    """Test deleting an inventory item."""
    item = InventoryItem(name="Item D", sku="SKU000", quantity=12, store_id=1)
    inventory_repo.create(item)
    inventory_repo.delete(item)
    assert inventory_repo.get_by_sku("SKU000") is None

