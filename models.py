from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    id: Optional[int]
    username: str
    email: str
    password: str

class Product(BaseModel):
    id: Optional[int]
    name: str
    description: Optional[str]
    price: float

class Order(BaseModel):
    id: Optional[int]
    user_id: int
    product_id: int
    quantity: int
