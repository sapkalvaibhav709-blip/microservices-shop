from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List


app = FastAPI(
    title="Payment Service",
    version="1.0.0"
)


class PaymentCreate(BaseModel):
    order_id: int
    amount: float
    payment_method: str


class Payment(PaymentCreate):
    id: int
    status: str
    transaction_id: str


payments = []


@app.get("/")
def root():
    return {
        "service": "payment-service",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "service": "payment-service",
        "status": "healthy"
    }


@app.post("/payments/", response_model=Payment)
def create_payment(payment: PaymentCreate):

    if payment.amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="Payment amount must be greater than zero"
        )

    new_payment = {
        "id": len(payments) + 1,
        "order_id": payment.order_id,
        "amount": payment.amount,
        "payment_method": payment.payment_method,
        "status": "SUCCESS",
        "transaction_id": f"TXN-{len(payments) + 1}"
    }

    payments.append(new_payment)

    return new_payment


@app.get("/payments/", response_model=List[Payment])
def get_payments():
    return payments


@app.get("/payments/{payment_id}", response_model=Payment)
def get_payment(payment_id: int):

    for payment in payments:
        if payment["id"] == payment_id:
            return payment

    raise HTTPException(
        status_code=404,
        detail="Payment not found"
    )