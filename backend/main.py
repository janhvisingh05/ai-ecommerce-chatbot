import logging
import sys

# 🔥 FORCE LOGGING (VISIBLE ALWAYS)
logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
    force=True
)

from fastapi import FastAPI
from routes import chat, auth
from database.db import engine
from database.models import Base

app = FastAPI()

print("🚀 FASTAPI STARTED", flush=True)

Base.metadata.create_all(bind=engine)

app.include_router(chat.router)
app.include_router(auth.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
    