from mvp.models.product import Product

def test_create_product(product_repo):
    """Test creating a new product."""
    product = Product(name="Apple")
    created = product_repo.create(product)
    assert created.id is not None
    assert created.name == "Apple"

def test_get_product_by_name(product_repo):
    """Test retrieving product by name."""
    product = Product(name="Banana")
    product_repo.create(product)
    retrieved = product_repo.get_by_name("Banana")
    assert retrieved.name == "Banana"

def test_get_all_products(product_repo):
    """Test retrieving all products."""
    product_repo.create(Product(name="Product1"))
    product_repo.create(Product(name="Product2"))
    products = product_repo.get_all()
    assert len(products) >= 2

def test_update_product(product_repo):
    """Test updating a product."""
    product = Product(name="Old Product")
    product_repo.create(product)
    product.name = "Updated Product"
    updated = product_repo.update(product)
    assert updated.name == "Updated Product"

def test_delete_product(product_repo):
    """Test deleting a product."""
    product = Product(name="Delete Product")
    product_repo.create(product)
    product_repo.delete(product)
    assert product_repo.get_by_name("Delete Product") is None
