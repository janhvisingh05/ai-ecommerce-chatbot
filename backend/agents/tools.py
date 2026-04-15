from langchain.tools import Tool
from services.product_service import search_products
from services.order_service import create_order, get_user_orders
from database.db import SessionLocal
from database.models import Product
from utils.logger import get_logger

import json

logger = get_logger("TOOLS")

SESSION_STORE = {}


def get_session(user_id):
    if user_id not in SESSION_STORE:
        SESSION_STORE[user_id] = {"last_products": []}
    return SESSION_STORE[user_id]


def extract_user_id(query):
    try:
        if isinstance(query, dict):
            return int(query.get("user_id"))

        if query.strip().startswith("{"):
            data = json.loads(query)
            return int(data.get("user_id"))

        return int(query.split("user_id=")[-1].strip())

    except:
        return None


def search_products_fn(query: str) -> str:
    print("\n🔍 TOOL SEARCH RAW:", query)

    logger.info(f"[search_products] INPUT → {query}")

    user_id = extract_user_id(query)
    results = search_products(query)

    if user_id:
        get_session(user_id)["last_products"] = results

    if not results:
        return "No products found."

    return "\n".join([
        f"{i+1}. {p['name']} - ₹{p['price']} ({p['brand']})"
        for i, p in enumerate(results[:5])
    ])


def create_order_fn(query: str) -> str:
    print("\n🛒 TOOL ORDER RAW:", query)

    logger.info(f"[create_order] INPUT → {query}")

    db = SessionLocal()

    try:
        if query.strip().startswith("{"):
            data = json.loads(query)
            user_id = int(data["user_id"])
            product_name = data.get("product_name", "")

        else:
            user_id = extract_user_id(query)
            product_name = query.lower().replace("buy", "").replace(f"user_id={user_id}", "").strip()

        q = query.lower()
        product = None

        if "second" in q:
            products = get_session(user_id)["last_products"]
            if len(products) >= 2:
                name = products[1]["name"]
                product = db.query(Product).filter(Product.name == name).first()

        else:
            product = db.query(Product).filter(
                Product.name.ilike(f"%{product_name}%")
            ).first()

        if not product:
            return "❌ Product not found."

        return create_order(user_id, product.name)

    finally:
        db.close()


def get_orders_fn(query: str) -> str:
    print("\n📦 TOOL TRACK RAW:", query)

    logger.info(f"[get_orders] INPUT → {query}")

    user_id = extract_user_id(query)
    return get_user_orders(user_id)


search_products_tool = Tool(
    name="search_products",
    func=search_products_fn,
    description="Search products"
)

create_order_tool = Tool(
    name="create_order",
    func=create_order_fn,
    description="Create order"
)

get_orders_tool = Tool(
    name="get_orders",
    func=get_orders_fn,
    description="Get orders"
)