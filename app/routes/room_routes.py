from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.room_model import Room
from app.schemas.room_schema import RoomCreate

router = APIRouter()

@router.post("/add-room")
def add_room(room: RoomCreate, db: Session = Depends(get_db)):

    new_room = Room(
        room_number=room.room_number,
        room_type=room.room_type,
        price=room.price
    )

    db.add(new_room)
    db.commit()
    db.refresh(new_room)

    return {
        "message": "Room added successfully"
    }


@router.get("/rooms")
def get_rooms(db: Session = Depends(get_db)):

    rooms = db.query(Room).all()

    return rooms