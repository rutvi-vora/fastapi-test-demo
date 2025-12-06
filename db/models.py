from sqlmodel import Field
from pydantic import BaseModel

from datetime import datetime

class CommonModel(BaseModel):
    created_at : datetime =  Field()
    updated_at : datetime =  Field()

class Product(CommonModel):
    id : int = Field(primary_key=True)
    category_id : int = Field()
    title : str = Field()
    description : str = Field()
    price : int = Field()
    status : str = Field()

class Category(BaseModel):
    id : int = Field(primary_key=True)
    name : str = Field()