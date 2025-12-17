def test_create_product(client):
    """Test creating a product via API."""
    response = client.post("/products/", json={"name": "Apple", "category": "Fruit", "brand": "Fresh"})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Apple"

def test_get_product(client):
    """Test retrieving a product by ID via API."""
    response = client.post("/products/", json={"name": "Banana"})
    product_id = response.json()["id"]

    response = client.get(f"/products/{product_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Banana"

def test_update_product(client):
    """Test updating a product via API."""
    response = client.post("/products/", json={"name": "Old Product"})
    product_id = response.json()["id"]

    response = client.put(f"/products/{product_id}", json={"name": "New Product", "category": "Category", "brand": "Brand"})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "New Product"

def test_delete_product(client):
    """Test deleting a product via API."""
    response = client.post("/products/", json={"name": "To Delete"})
    product_id = response.json()["id"]

    response = client.delete(f"/products/{product_id}")
    assert response.status_code == 200
    assert response.json()["detail"] == "Product deleted successfully"
