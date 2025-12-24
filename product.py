from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from schemas import product_create as ProductCreate
import crud

router = APIRouter(prefix="/products")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(db, product.name, product.price, product.description)

@router.get("/")
def get_products(db: Session = Depends(get_db)):
    return crud.get_products(db)
