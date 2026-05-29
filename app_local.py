from fastapi import FastAPI
from products import products
from models import Product
from db import session, engine
import database_models

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)


@app.get("/")
async def root():
    return {"message": "hello from server"}


@app.get("/products")
async def get_products():
    db = session()
    db.query()
    return products


@app.get("/products/{id}")
async def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product
    return {"message": "Product not found"}


@app.post("/product")
async def add_products(product: Product):
    products.append(product)
    return products


@app.put("/product")
async def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return {"message": "Product updated successfully"}
    return {"message": "Product not found"}


@app.delete("/product")
async def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return {"message": "Product deleted successfully"}
    return {"message": "Product not found"}
