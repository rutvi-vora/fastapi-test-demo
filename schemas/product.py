from datetime import datetime

from pydantic import BaseModel


class Category:
    id: int
    name: str

class Product(BaseModel):
    id: int
    title: str
    description = str
    price: int
    status: str
    category_id: Category
    created_at: datetime
    updated_at: datetime