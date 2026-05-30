from fastapi import FastAPI

from app.database import engine, Base

from app.models.user_model import User
from app.models.room_model import Room
from app.models.booking_model import Booking

from app.routes.auth_routes import router
from app.routes.room_routes import router as room_router
from app.routes.booking_routes import router as booking_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)
app.include_router(room_router)
app.include_router(booking_router)

@app.get("/")
def home():
    return {"message": "Room Booking API Running"}