from agents.product_agent import get_product_agent
from agents.order_agent import handle_order
from agents.faq_agent import handle_faq

from utils.logger import get_logger
from langchain_google_genai import ChatGoogleGenerativeAI

logger = get_logger("SUPERVISOR")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key="YOUR_API_KEY"
)

USER_MEMORY = {}


def detect_intent(query: str):
    q = query.lower()

    # ✅ RULE BASED FIRST
    if any(word in q for word in ["buy", "purchase", "order"]):
        return "buy"

    if any(word in q for word in ["track", "status", "where is my order"]):
        return "track"

    if any(word in q for word in ["return", "refund", "delivery", "cancel"]):
        return "faq"

    # ✅ LLM fallback
    try:
        prompt = f"""
Classify intent into one word:
search, buy, track, faq

Query: {query}
Answer ONLY one word.
"""
        res = llm.invoke(prompt)
        intent = res.content.strip().lower()

        if intent in ["buy", "track", "faq", "search"]:
            return intent

    except Exception as e:
        logger.error(f"Intent detection failed: {e}")

    return "search"


def update_memory(user_id, query):
    if user_id not in USER_MEMORY:
        USER_MEMORY[user_id] = {}

    mem = USER_MEMORY[user_id]
    mem["last_query"] = query

    q = query.lower()

    if "cheap" in q:
        mem["preference"] = "cheap"
    elif "premium" in q or "best" in q:
        mem["preference"] = "premium"

    if "laptop" in q:
        mem["category"] = "Laptop"
    elif "phone" in q or "mobile" in q:
        mem["category"] = "Mobile"


def route_query(query: str, user_id: int = None):
    print("DEBUG SUPERVISOR HIT")  # ✅ DEBUG

    logger.info(f"Incoming query: {query} | user_id={user_id}")

    try:
        intent = detect_intent(query)
        logger.info(f"Detected intent: {intent}")

        if user_id:
            update_memory(user_id, query)

        # ✅ FIXED ROUTING
        if intent in ["buy", "track"]:
            return handle_order(query, user_id)

        if intent == "faq":
            return handle_faq(query)

        # search
        memory = USER_MEMORY.get(user_id, {})
        agent = get_product_agent()

        result = agent.invoke({
            "input": query,
            "memory": memory
        })

        return result.get("output", str(result))

    except Exception as e:
        logger.error(f"Routing failed: {e}")

        agent = get_product_agent()
        result = agent.invoke({"input": query})
        return result.get("output", "Something went wrong.")