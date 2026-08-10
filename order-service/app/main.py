from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import requests


app = FastAPI(
    title="Order Service",
    version="1.0.0"
)


PRODUCT_SERVICE = "http://product-service:8002"


class OrderCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int


class Order(OrderCreate):
    id: int
    total_price: float
    status: str


orders = []


@app.get("/")
def root():
    return {
        "service": "order-service",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "service": "order-service",
        "status": "healthy"
    }


@app.post("/orders/", response_model=Order)
def create_order(order: OrderCreate):

    if order.quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be greater than 0"
        )

    # Call Product Service
    try:
        response = requests.get(
            f"{PRODUCT_SERVICE}/products/{order.product_id}",
            timeout=5
        )
    except requests.RequestException:
        raise HTTPException(
            status_code=503,
            detail="Product service unavailable"
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    product = response.json()

    # Check stock
    if product["stock"] < order.quantity:
        raise HTTPException(
            status_code=400,
            detail="Insufficient product stock"
        )

    total_price = product["price"] * order.quantity

    new_order = {
        "id": len(orders) + 1,
        "user_id": order.user_id,
        "product_id": order.product_id,
        "quantity": order.quantity,
        "total_price": total_price,
        "status": "CREATED"
    }

    orders.append(new_order)

    return new_order


@app.get("/orders/", response_model=List[Order])
def get_orders():
    return orders


@app.get("/orders/{order_id}", response_model=Order)
def get_order(order_id: int):

    for order in orders:
        if order["id"] == order_id:
            return order

    raise HTTPException(
        status_code=404,
        detail="Order not found"
    )