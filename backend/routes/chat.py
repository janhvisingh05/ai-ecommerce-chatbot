from fastapi import APIRouter
from pydantic import BaseModel
from agents.agent import run_agent
from utils.logger import get_logger

router = APIRouter()
logger = get_logger("CHAT_ROUTE")


class ChatRequest(BaseModel):
    query: str
    user_id: int | None = None


@router.post("/chat")
def chat(req: ChatRequest):
    # ✅ KEEP EXISTING PRINT
    print("CHAT:", req.query)

    # ✅ NEW STRUCTURED LOG
    logger.info(f"Incoming query: {req.query} | user={req.user_id}")

    response = run_agent(req.query, req.user_id)

    # ✅ KEEP EXISTING PRINT
    print("RESPONSE:", response)

    return {"response": response}