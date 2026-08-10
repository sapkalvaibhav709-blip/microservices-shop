from fastapi import FastAPI, Request
from fastapi.responses import Response

import requests


app = FastAPI(
    title="E-Commerce API Gateway",
    version="1.0.0"
)


USER_SERVICE = "http://user-service:8001"
PRODUCT_SERVICE = "http://product-service:8002"
ORDER_SERVICE = "http://order-service:8003"
PAYMENT_SERVICE = "http://payment-service:8004"
NOTIFICATION_SERVICE = "http://notification-service:8005"


@app.get("/")
def root():

    return {
        "application": "Microservices Shopping App",
        "service": "API Gateway",
        "status": "running"
    }


@app.get("/health")
def health():

    return {
        "service": "api-gateway",
        "status": "healthy"
    }


# -------------------------
# USER SERVICE
# -------------------------

@app.get("/users")
def get_users():

    response = requests.get(
        f"{USER_SERVICE}/users/"
    )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type="application/json"
    )


@app.get("/users/{user_id}")
def get_user(user_id: int):

    response = requests.get(
        f"{USER_SERVICE}/users/{user_id}"
    )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type="application/json"
    )


@app.post("/users")
def create_user(user: dict):

    response = requests.post(
        f"{USER_SERVICE}/users/",
        json=user
    )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type="application/json"
    )


# -------------------------
# PRODUCT SERVICE
# -------------------------

@app.get("/products")
def get_products():

    response = requests.get(
        f"{PRODUCT_SERVICE}/products/"
    )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type="application/json"
    )


@app.get("/products/{product_id}")
def get_product(product_id: int):

    response = requests.get(
        f"{PRODUCT_SERVICE}/products/{product_id}"
    )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type="application/json"
    )


@app.post("/products")
def create_product(product: dict):

    response = requests.post(
        f"{PRODUCT_SERVICE}/products/",
        json=product
    )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type="application/json"
    )


# -------------------------
# ORDER SERVICE
# -------------------------

@app.get("/orders")
def get_orders():

    response = requests.get(
        f"{ORDER_SERVICE}/orders/"
    )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type="application/json"
    )


@app.post("/orders")
def create_order(order: dict):

    response = requests.post(
        f"{ORDER_SERVICE}/orders/",
        json=order
    )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type="application/json"
    )


# -------------------------
# PAYMENT SERVICE
# -------------------------

@app.post("/payments")
def process_payment(payment: dict):

    response = requests.post(
        f"{PAYMENT_SERVICE}/payments/",
        json=payment
    )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type="application/json"
    )


# -------------------------
# NOTIFICATION SERVICE
# -------------------------

@app.post("/notifications")
def send_notification(notification: dict):

    response = requests.post(
        f"{NOTIFICATION_SERVICE}/notifications/",
        json=notification
    )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type="application/json"
    )