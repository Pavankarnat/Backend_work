from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from schemas import order_create as OrderCreate
import crud

router = APIRouter(prefix="/orders")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def place_order(order: OrderCreate, db: Session = Depends(get_db)):
    return crud.create_order(db, order.user_id, order.product_id, order.quantity)

@router.get("/")
def get_orders(db: Session = Depends(get_db)):
    return crud.get_orders(db)
