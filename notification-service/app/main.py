from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List


app = FastAPI(
    title="Notification Service",
    version="1.0.0"
)


class NotificationCreate(BaseModel):
    user_id: int
    message: str


class Notification(NotificationCreate):
    id: int
    status: str


notifications = []


@app.get("/")
def root():
    return {
        "service": "notification-service",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "service": "notification-service",
        "status": "healthy"
    }


@app.post("/notifications/", response_model=Notification)
def create_notification(notification: NotificationCreate):

    new_notification = {
        "id": len(notifications) + 1,
        "user_id": notification.user_id,
        "message": notification.message,
        "status": "SENT"
    }

    notifications.append(new_notification)

    return new_notification


@app.get("/notifications/", response_model=List[Notification])
def get_notifications():
    return notifications


@app.get("/notifications/{notification_id}", response_model=Notification)
def get_notification(notification_id: int):

    for notification in notifications:
        if notification["id"] == notification_id:
            return notification

    raise HTTPException(
        status_code=404,
        detail="Notification not found"
    )