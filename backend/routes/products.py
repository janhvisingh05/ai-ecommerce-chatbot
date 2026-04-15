from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from services.product_service import search_products

router = APIRouter(prefix="/products")


@router.get("/search")
def search(query: str, db: Session = Depends(get_db)):
    results = search_products(db, query)
    return results