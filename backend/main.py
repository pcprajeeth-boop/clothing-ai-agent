from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from backend.database import (
    create_database,
    add_product,
    get_products,
    delete_product,
    update_product
)

from backend.models import Product

app = FastAPI()

templates = Jinja2Templates(directory="templates")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

create_database()


@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html"
    )


@app.get("/products")
def products():

    return get_products()


@app.get("/stats")
def get_stats():

    products = get_products()

    total_products = len(products)

    total_stock = sum(
        product["stock"]
        for product in products
    )

    low_stock = len(
        [
            product
            for product in products
            if product["stock"] <= 5
        ]
    )

    return {
        "total_products": total_products,
        "total_stock": total_stock,
        "low_stock": low_stock
    }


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