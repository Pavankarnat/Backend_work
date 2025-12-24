from fastapi import FastAPI
from database import engine, Base
import users
import product as products
import order as orders

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Simple E-Commerce API")

app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)
