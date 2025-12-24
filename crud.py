from  sqlalchemy.orm import Session
from models import user,product,order
def create_user(db:Session,user_name:str,user_email:str):
    db_user=user(name=user_name,email=user_email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
def get_users(db:Session):
    return db.query(user).all()
def create_product(db:Session,product_name:str,product_price:float,product_description:str):
    db_product=product(name=product_name,price=product_price,description=product_description)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product   
def get_products(db:Session):
    return db.query(product).all()
def create_order(db:Session,user_id:int,product_id:int,quantity:int):
    db_order=order(user_id=user_id,product_id=product_id,quantity=quantity)
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order
def get_orders(db:Session):
    return db.query(order).all()