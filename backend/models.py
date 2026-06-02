from pydantic import BaseModel

class Product(BaseModel):
    name: str
    size: str
    color: str
    price: float
    stock: int