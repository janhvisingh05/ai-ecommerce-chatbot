from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from services.order_service import create_order, get_order

router = APIRouter(prefix="/orders")


@router.post("/")
def create(user_id: int, items: list, db: Session = Depends(get_db)):
    order = create_order(db, user_id, items)
    return {"order_id": order.id}


@router.get("/{order_id}")
def get(order_id: int, db: Session = Depends(get_db)):
    order = get_order(db, order_id)
    return order