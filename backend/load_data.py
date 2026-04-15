import json
from backend.database.db import SessionLocal
from backend.database.models import Product

db = SessionLocal()

with open("data/sample_products.json") as f:
    products = json.load(f)

for p in products:
    product = Product(
        name=p["name"],
        brand=p["brand"],
        category=p["category"],
        price=p["price"],
        color=p["color"],
        specs=p["specs"],
        stock=p["stock"],
        rating=p["rating"],
        description=p["description"]
    )
    db.add(product)

db.commit()
db.close()

print("✅ Data inserted")