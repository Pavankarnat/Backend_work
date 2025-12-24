from pydantic import BaseModel
class user_create(BaseModel):
    name:str
    email:str

class product_create(BaseModel):
    name:str
    price:float
    description:str

class order_create(BaseModel):
    user_id:int
    product_id:int
    quantity:int