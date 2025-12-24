from sqlalchemy import Column,Integer,String,Float
from database import Base
class user(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    email=Column(String,unique=True,index=True,nullable=False)

class product(Base):
    __tablename__="products"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    price=Column(Float,nullable=False)
    description=Column(String,nullable=True)

class order(Base):
    __tablename__="orders"
    id=Column(Integer,primary_key=True,index=True)
    user_id=Column(Integer,nullable=False)
    product_id=Column(Integer,nullable=False)
    quantity=Column(Integer,nullable=False)

