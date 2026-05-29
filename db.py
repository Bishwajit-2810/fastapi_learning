from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# postgresql://postgres:yourpassword@localhost:5432/products_app
db_url = "postgresql://postgres@localhost:5432/bishwajit"
engine = create_engine(db_url)
session = sessionmaker(autoflush=False, autocommit=False, bind=engine)
