from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.database import (
    create_database,
    add_product,
    get_products,
    delete_product,
    update_product
)
from backend.models import Product

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

create_database()

@app.get("/")
def home():
    return {
        "message": "Clothing AI Agent Running"
    }

@app.get("/products")
def products():
    return get_products()

@app.post("/products")
def create_product(product: Product):

    add_product(
        product.name,
        product.size,
        product.color,
        product.price,
        product.stock
    )

    return {
        "message": "Product Added Successfully"
    }
@app.delete("/products/{product_id}")
def remove_product(product_id: int):

    delete_product(product_id)

    return {
        "message": "Product Deleted"
    }
@app.put("/products/{product_id}")
def edit_product(
    product_id: int,
    product: Product
):

    update_product(
        product_id,
        product.name,
        product.size,
        product.color,
        product.price,
        product.stock
    )

    return {
        "message": "Product Updated"
    }