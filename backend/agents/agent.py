from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from agents.tools import search_products_tool, create_order_tool, get_orders_tool
from utils.logger import get_logger

logger = get_logger("AGENT")

# 🔥 KEEP your print logger ALSO
def log(*args):
    print("👉", *args, flush=True)


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key="YOUR_API_KEY"
)

tools = [
    search_products_tool,
    create_order_tool,
    get_orders_tool
]

agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True,
    handle_parsing_errors=True
)


def run_agent(query: str, user_id: int):
    try:
        log("NEW QUERY:", query, "| user:", user_id)
        logger.info(f"QUERY → {query}")

        from agents.tools import SESSION_STORE

        # ✅ cheaper logic (unchanged)
        if "cheaper" in query.lower():
            products = SESSION_STORE.get(user_id, {}).get("last_products", [])
            if products:
                cheapest = sorted(products, key=lambda x: x["price"])[0]
                return f"The cheapest option is {cheapest['name']} at ₹{cheapest['price']}."

        # ✅ agent call (unchanged)
        tool_output = agent.run(f"{query} user_id={user_id}")

        log("TOOL OUTPUT:", tool_output)

        # ✅ structured log
        logger.info(f"TOOL OUTPUT → {tool_output}")

        # ✅ final LLM (unchanged)
        final = llm.invoke(
            f"""
User: {query}

Products:
{tool_output}

Respond like a smart shopping assistant.
Give recommendation.
"""
        ).content

        log("FINAL:", final)

        # ✅ structured log
        logger.info(f"FINAL → {final}")

        return final

    except Exception as e:
        log("ERROR:", str(e))
        logger.error(f"ERROR → {str(e)}")
        return f"❌ Error: {str(e)}"