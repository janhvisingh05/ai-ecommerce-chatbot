from pydantic import BaseModel


class ProductBase(BaseModel):
    name: str
    brand: str
    category: str
    price: float


class UserCreate(BaseModel):
    name: str
    email: str
    password: str