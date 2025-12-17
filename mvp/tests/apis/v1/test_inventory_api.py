import pytest
import uuid

@pytest.fixture
def unique_sku():
    """Generate a unique SKU for each test."""
    return f"SKU-{uuid.uuid4()}"

def test_create_inventory_item(client, unique_sku):
    """Test creating an inventory item via API."""
    response = client.post("/inventory/", json={
        "name": "Item A",
        "sku": unique_sku,
        "quantity": 10,
        "store_id": 1
    })
    assert response.status_code == 200
    data = response.json()
    assert data["sku"] == unique_sku

def test_get_inventory_item(client, unique_sku):
    """Test retrieving an inventory item via API."""
    # First, create the item
    response = client.post("/inventory/", json={
        "name": "Item B",
        "sku": unique_sku,
        "quantity": 5,
        "store_id": 1
    })
    item_id = response.json()["id"]

    # Then, retrieve it
    response = client.get(f"/inventory/{item_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Item B"

def test_update_inventory_item(client, unique_sku):
    """Test updating an inventory item via API."""
    # First, create the item
    response = client.post("/inventory/", json={
        "name": "Old Item",
        "sku": unique_sku,
        "quantity": 2,
        "store_id": 1
    })
    item_id = response.json()["id"]

    # Then, update it
    response = client.put(f"/inventory/{item_id}", json={
        "name": "New Item",
        "sku": unique_sku,  # Keep same SKU
        "quantity": 20,
        "store_id": 1
    })
    assert response.status_code == 200
    data = response.json()
    assert data["quantity"] == 20

def test_delete_inventory_item(client, unique_sku):
    """Test deleting an inventory item via API."""
    response = client.post("/inventory/", json={
        "name": "To Delete",
        "sku": unique_sku,
        "quantity": 1,
        "store_id": 1
    })
    item_id = response.json()["id"]

    response = client.delete(f"/inventory/{item_id}")
    assert response.status_code == 200
    assert response.json()["detail"] == "Inventory item deleted successfully"
