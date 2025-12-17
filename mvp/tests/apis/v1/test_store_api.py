def test_create_store(client):
    """Test creating a store via API."""
    response = client.post("/stores/", json={"name": "Test Store", "location": "Lagos"})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Store"
    assert "id" in data

def test_get_store(client):
    """Test retrieving a store by ID via API."""
    # First, create a store
    response = client.post("/stores/", json={"name": "Store2", "location": "Abuja"})
    store_id = response.json()["id"]

    # Get store
    response = client.get(f"/stores/{store_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Store2"

def test_update_store(client):
    """Test updating a store via API."""
    response = client.post("/stores/", json={"name": "Old Store"})
    store_id = response.json()["id"]

    response = client.put(f"/stores/{store_id}", json={"name": "New Store", "location": "Ibadan"})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "New Store"
    assert data["location"] == "Ibadan"

def test_delete_store(client):
    """Test deleting a store via API."""
    response = client.post("/stores/", json={"name": "To Delete"})
    store_id = response.json()["id"]

    response = client.delete(f"/stores/{store_id}")
    assert response.status_code == 200
    assert response.json()["detail"] == "Store deleted successfully"

    # Confirm deletion
    response = client.get(f"/stores/{store_id}")
    assert response.status_code == 404
