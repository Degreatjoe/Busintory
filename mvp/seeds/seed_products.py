"""
Seed Nigerian-focused products into the database.
"""

from mvp.db import SessionLocal
from mvp.models.product import Product

def seed_products(db):
    """Insert sample Nigerian products into the database."""
    products = [
        # Food Staples
        Product(name="Indomie Instant Noodles", category="Food", brand="Indomie", cost_price=200, description="Popular instant noodles in Nigeria"),
        Product(name="Dangote Sugar", category="Food", brand="Dangote", cost_price=500, description="Refined sugar"),
        Product(name="Nigerian Garri", category="Food", brand="Local", cost_price=150, description="Cassava-based staple"),
        Product(name="Golden Penny Spaghetti", category="Food", brand="Golden Penny", cost_price=350, description="Popular spaghetti brand"),
        Product(name="Nigerian Rice", category="Food", brand="Local", cost_price=400, description="Locally produced rice"),
        Product(name="Maggi Cubes", category="Food", brand="Maggi", cost_price=50, description="Flavor seasoning cubes"),
        Product(name="Peak Milk", category="Beverage", brand="Peak", cost_price=600, description="Fortified powdered milk"),
        Product(name="Peak Evaporated Milk", category="Beverage", brand="Peak", cost_price=400, description="Evaporated milk for cooking"),
        Product(name="Eva Drinking Water", category="Beverage", brand="Eva", cost_price=100, description="Packaged drinking water"),
        Product(name="Star Lager Beer", category="Beverage", brand="Star", cost_price=800, description="Popular Nigerian beer"),
        Product(name="Cuppy Noodles", category="Food", brand="Cuppy", cost_price=200, description="Instant noodles"),
        Product(name="Milo Chocolate Drink", category="Beverage", brand="Nestle Milo", cost_price=500, description="Fortified chocolate drink"),

        # Snacks
        Product(name="Chipsy Potato Chips", category="Food", brand="Chipsy", cost_price=250, description="Potato chips snack"),
        Product(name="Peperami Sausage", category="Food", brand="Local", cost_price=150, description="Meat snack"),
        Product(name="Tasty Tom Tomato Paste", category="Food", brand="Tasty Tom", cost_price=300, description="Tomato paste for cooking"),

        # Household
        Product(name="Sunlight Soap", category="Household", brand="Sunlight", cost_price=350, description="Laundry soap"),
        Product(name="Jik Bleach", category="Household", brand="Jik", cost_price=400, description="Cleaning bleach"),
        Product(name="Omo Detergent", category="Household", brand="Omo", cost_price=600, description="Laundry detergent"),
        Product(name="Sunlight Dishwashing Liquid", category="Household", brand="Sunlight", cost_price=500, description="Dish soap"),

        # Personal Care
        Product(name="Closeup Toothpaste", category="Personal Care", brand="Closeup", cost_price=400, description="Toothpaste for fresh breath"),
        Product(name="Dettol Soap", category="Personal Care", brand="Dettol", cost_price=300, description="Antibacterial soap"),
        Product(name="Vaseline Petroleum Jelly", category="Personal Care", brand="Vaseline", cost_price=700, description="Skin moisturizer"),
        Product(name="Nivea Body Lotion", category="Personal Care", brand="Nivea", cost_price=1500, description="Body lotion for skin care"),

        # Beverages
        Product(name="Coca-Cola", category="Beverage", brand="Coca-Cola", cost_price=300, description="Carbonated soft drink"),
        Product(name="Fanta Orange", category="Beverage", brand="Fanta", cost_price=300, description="Orange soda"),
        Product(name="Pepsi", category="Beverage", brand="Pepsi", cost_price=300, description="Carbonated soft drink"),
        Product(name="Maltina", category="Beverage", brand="Maltina", cost_price=400, description="Non-alcoholic malt drink"),
        Product(name="Bigi Water", category="Beverage", brand="Bigi", cost_price=100, description="Packaged drinking water"),

        # Canned and Packaged Foods
        Product(name="Gino Sardines", category="Food", brand="Gino", cost_price=400, description="Canned sardines in tomato sauce"),
        Product(name="Grandpa Corned Beef", category="Food", brand="Grandpa", cost_price=1200, description="Canned corned beef"),
        Product(name="Sunfoil Vegetable Oil", category="Food", brand="Sunfoil", cost_price=1200, description="Cooking vegetable oil"),
        Product(name="Honeywell Cornflakes", category="Food", brand="Honeywell", cost_price=1500, description="Breakfast cereal"),
        Product(name="Golden Morn", category="Food", brand="Nestle", cost_price=1000, description="Fortified breakfast cereal"),
    ]

    for product in products:
        db.add(product)
    db.commit()
    print(f"Seeded {len(products)} Nigerian-focused products.")

if __name__ == "__main__":
    db = SessionLocal()
    try:
        seed_products(db)
    finally:
        db.close()
