from backend.services.product_service import (
    search_products,
    rank_products,
    get_recommendations
)
from backend.utils.logger import get_logger

logger = get_logger("PRODUCT_AGENT")


def get_product_agent():
    class ProductAgent:
        def invoke(self, inputs):
            query = inputs.get("input", "")
            memory = inputs.get("memory", {})

            logger.info(f"Agent query: {query} | memory={memory}")

            results = search_products(query, memory)
            results = rank_products(results, query, memory)

            if not results:
                return {"output": "😕 No products found."}

            results = results[:3]

            response = "🛍 Here are the best options:\n\n"

            for p in results:
                response += f"""
👉 {p['name']} ({p['brand']})
💰 ₹{p['price']}
📦 {p['category']}
📝 {p['description']}

"""

            # recommendations
            recs = get_recommendations(results[0]["category"])

            response += "\n💡 Suggestions:\n"
            for r in recs:
                response += f"- {r}\n"

            response += "\nYou can say 'buy iphone' or 'track my order'."

            return {"output": response.strip()}

    return ProductAgent()