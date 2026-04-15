from database.db import SessionLocal
from database.models import Order, Product
from utils.logger import get_logger

logger = get_logger("ORDER_SERVICE")


def create_order(user_id: int, query: str):
    db = SessionLocal()

    try:
        logger.info(f"Creating order for user={user_id} query={query}")

        product = db.query(Product).filter(
            Product.name.ilike(f"%{query}%")
        ).first()

        if not product:
            return "❌ Product not found."

        order = Order(
            user_id=user_id,
            total_price=product.price,
            status="placed"
        )

        db.add(order)
        db.commit()
        db.refresh(order)

        return f"✅ Order placed!\nOrder ID: {order.id}\nStatus: placed"

    finally:
        db.close()


def get_user_orders(user_id: int):
    db = SessionLocal()

    try:
        orders = db.query(Order).filter(Order.user_id == user_id).all()

        if not orders:
            return "📭 No orders yet."

        response = ""

        for o in orders:
            emoji = {
                "placed": "🟡",
                "shipped": "🚚",
                "out_for_delivery": "📦",
                "delivered": "✅"
            }.get(o.status, "📦")

            response += f"{emoji} Order #{o.id} → {o.status}\n"

        return response

    finally:
        db.close()


def advance_order_status(order_id: int):
    db = SessionLocal()

    try:
        order = db.query(Order).filter(Order.id == order_id).first()

        flow = ["placed", "shipped", "out_for_delivery", "delivered"]

        if order and order.status in flow:
            idx = flow.index(order.status)
            if idx < len(flow) - 1:
                order.status = flow[idx + 1]

        db.commit()

        return f"Order {order.id} updated to {order.status}"

    finally:
        db.close()