from database.db import SessionLocal
from database.models import Product
from utils.logger import get_logger

logger = get_logger("PRODUCT_SERVICE")


def search_products(query: str):
    db = SessionLocal()

    try:
        # ✅ FIX dict input issue
        if isinstance(query, dict):
            query = query.get("query", "")

        q = query.lower()

        logger.info(f"QUERY → {q}")

        print("SEARCH:", q)

        category = None
        if "laptop" in q:
            category = "Laptop"
        elif "phone" in q or "mobile" in q:
            category = "Mobile"

        if category:
            products = db.query(Product).filter(Product.category == category).all()
        else:
            products = db.query(Product).all()

        # remove duplicates
        seen = set()
        unique = []
        for p in products:
            key = (p.name, p.brand)
            if key not in seen:
                seen.add(key)
                unique.append(p)

        logger.info(f"FILTERED PRODUCTS → {len(unique)} found")

        return [
            {
                "name": p.name,
                "price": p.price,
                "description": p.description,
                "category": p.category,
                "brand": p.brand
            }
            for p in unique
        ]

    finally:
        db.close()