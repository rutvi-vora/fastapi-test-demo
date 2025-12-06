from ..main import app
from typing import Annotated
from fastapi.security import OAuth2PasswordBearer
from fastapi.exceptions import HTTPException
from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
import jwt
from fastapi import Depends, Response

from schemas.product import Product, Token, User
from db.query import create_product, update_product, delete_product_by_id, get_product_by_id, get_products

from cryptography.fernet import Fernet

key = "demo_key"

f = Fernet(key)

oauth2_scheme = OAuth2PasswordBearer(token_url="token")
password_hash = PasswordHash.recommended()

SECRET_KEY = "SECRET_KEY"
ALGORITHM = "HS256"

fake_users_db = {
    "user": {
        "username": "user",
        "hashed_password": "password"
    }
}

def verify_password(password, hashed_password):
    password_hash.verify(password, hashed_password)

def get_user(db, username):
    if username in db:
        user_dict = db[username]
        return user_dict

def authenticate_user(fake_db, username, password):
    user = get_user(fake_db, username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user

def create_access_token(data: dict):
    data_to_encode = data.copy()
    expires = datetime.now(timezone.utc) + timedelta(minutes=15)
    data_to_encode["expiry"] = expires
    token = jwt.encode(data_to_encode, SECRET_KEY, ALGORITHM)
    return token

def get_current_active_user(token):
    user = jwt.decode(token)
    return User(**user)

@app.post("/token")
async def login(form_data: Annotated[OAuth2PasswordBearer, Depends()]):
    user = authenticate_user(fake_users_db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=401
        )
    access_token = create_access_token(data={"sub": user.username})
    return Token(token=access_token, token_type="bearer")

@app.post("/product/")
def add_product(current_user: Annotated[User, Depends(get_current_active_user)], product: Product):
    product = create_product(**product)
    encrypted_data = f.encrypt(product.dict())
    return Response(content=encrypted_data)


@app.put("/product/{product_id}")
def edit_product(current_user: Annotated[User, Depends(get_current_active_user)], product_id: int, product: Product):
    product = update_product(product_id, **product)
    encrypted_data = f.encrypt(product.dict())
    return Response(content=encrypted_data)

@app.get("/product/{product_id}")
def get_product(current_user: Annotated[User, Depends(get_current_active_user)], product_id: int):
    product = get_product_by_id(product_id)
    encrypted_data = f.encrypt(product.dict())
    return Response(content=encrypted_data)

@app.get("/products/")
def get_all_products(current_user: Annotated[User, Depends(get_current_active_user)],):
    products = get_products()
    encrypted_data = f.encrypt(products)
    return Response(content=encrypted_data)

@app.delete("/product/{product_id}")
def delete_product(current_user: Annotated[User, Depends(get_current_active_user)], product_id: int):
    delete_product_by_id(product_id)
    return {"success": True}