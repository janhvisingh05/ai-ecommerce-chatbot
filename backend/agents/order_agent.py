from backend.services.order_service import (
    create_order,
    get_user_orders,
    advance_order_status
)

from backend.utils.logger import get_logger

logger = get_logger("ORDER_AGENT")


def handle_order(query: str, user_id: int = None):
    logger.info(f"Order query: {query} | user={user_id}")

    if not user_id:
        return "🔐 Please login first."

    q = query.lower()

    # track
    if "track" in q or "status" in q:
        return get_user_orders(user_id)

    # update
    if "update" in q:
        for word in q.split():
            if word.isdigit():
                return advance_order_status(int(word))

    # buy
    if "buy" in q or "purchase" in q:
        words = q.replace("buy", "").replace("purchase", "").split()
        product = " ".join(words).strip()

        if not product:
            return "❌ Please specify product name (e.g., 'buy iphone 14')"

        return create_order(user_id, product)

    return "Try 'buy iphone' or 'track my order'"