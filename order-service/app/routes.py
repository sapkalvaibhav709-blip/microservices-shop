import os
import requests

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from .database import get_db
from .models import Order
from .schemas import OrderCreate, OrderResponse


router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


PRODUCT_SERVICE_URL = os.getenv(
    "PRODUCT_SERVICE_URL",
    "http://product-service:8002"
)


@router.post(
    "/",
    response_model=OrderResponse
)
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db)
):

    try:

        response = requests.get(
            f"{PRODUCT_SERVICE_URL}/products/{order.product_id}"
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

    if product["stock"] < order.quantity:

        raise HTTPException(
            status_code=400,
            detail="Insufficient stock"
        )

    total_price = (
        product["price"] *
        order.quantity
    )

    new_order = Order(
        user_id=order.user_id,
        product_id=order.product_id,
        quantity=order.quantity,
        total_price=total_price,
        status="CREATED"
    )

    db.add(new_order)

    db.commit()

    db.refresh(new_order)

    return new_order


@router.get(
    "/",
    response_model=list[OrderResponse]
)
def get_orders(
    db: Session = Depends(get_db)
):

    return db.query(Order).all()