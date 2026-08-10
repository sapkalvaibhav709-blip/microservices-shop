from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List


app = FastAPI(
    title="Product Service",
    version="1.0.0"
)


class ProductCreate(BaseModel):
    name: str
    description: str
    price: float
    stock: int


class Product(ProductCreate):
    id: int


products = []


@app.get("/")
def root():
    return {
        "service": "product-service",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "service": "product-service",
        "status": "healthy"
    }


@app.post("/products/", response_model=Product)
def create_product(product: ProductCreate):

    new_product = {
        "id": len(products) + 1,
        "name": product.name,
        "description": product.description,
        "price": product.price,
        "stock": product.stock
    }

    products.append(new_product)

    return new_product


@app.get("/products/", response_model=List[Product])
def get_products():
    return products


@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):

    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )