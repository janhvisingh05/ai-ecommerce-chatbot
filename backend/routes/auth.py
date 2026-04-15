from fastapi import APIRouter
from pydantic import BaseModel
from database.db import SessionLocal
from database.models import User

router = APIRouter()


class LoginRequest(BaseModel):
    email: str


@router.post("/login")
def login(req: LoginRequest):
    db = SessionLocal()

    user = db.query(User).filter(User.email == req.email).first()

    if not user:
        user = User(
            email=req.email,
            name=req.email.split("@")[0],
            password="temp"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    db.close()

    return {"user_id": user.id, "email": user.email}