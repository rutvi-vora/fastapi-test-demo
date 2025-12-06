from models import Product
from config import SessonLocal


session = SessonLocal()

def create_product(product):
    product = Product(**product)
    session.add(product)
    session.commit()
    return product


def update_product(product_id, product):
    product = session.query(Product).filter_by(id=product_id).first()
    product = Product(**product)
    session.commit()
    return product

def get_product_by_id(product_id):
    product = session.query(Product).filter_by(id=product_id).first()
    return product

def get_products():
    products = session.query(Product).order_by(Product.title).all()
    return products

def delete_product_by_id(product_id):
    product = session.query(Product).filter_by(id=product_id).first()
    product.delete()
    return

def create_category(category):
    category = category(create_category)
    session.add(category)
    session.commit()
    return