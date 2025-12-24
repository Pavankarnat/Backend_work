from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker
db_url="postgresql://postgres:1234@localhost:1234/productdb"
engine=create_engine(db_url)
SessionLocal=sessionmaker(bind=engine)
Base=declarative_base()
