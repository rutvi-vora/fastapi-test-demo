from ..main import app
from typing import Annotated

from schemas.product import Category, User
from db.query import create_category
from product import get_current_active_user, f

from fastapi import Depends, Response

@app.post("/category/")
def add_category(current_user: Annotated[User, Depends(get_current_active_user)], category: Category):
    category = create_category(**category)
    encrypted_data = f.encrypt(category.dict())
    return Response(content=encrypted_data)
