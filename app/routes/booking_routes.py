from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app.models.booking_model import Booking
from app.schemas.booking_schema import BookingCreate
from app.utils.auth import verify_token

router = APIRouter()

@router.post("/book-room")
def book_room(
    booking: BookingCreate,
    db: Session = Depends(get_db)
    #user: str = Depends(verify_token)
):

    check_in_date = datetime.strptime(
        booking.check_in,
        "%Y-%m-%d"
    )

    check_out_date = datetime.strptime(
        booking.check_out,
        "%Y-%m-%d"
    )

    if check_out_date <= check_in_date:
        return {
            "message": "Check-out date must be after check-in date"
        }

    existing_booking = db.query(Booking).filter(
        Booking.room_number == booking.room_number,
        Booking.check_in == booking.check_in
    ).first()

    if existing_booking:
        return {
            "message": "Room already booked for this date"
        }

    new_booking = Booking(
        user_email=booking.user_email,
        room_number=booking.room_number,
        check_in=booking.check_in,
        check_out=booking.check_out
    )

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return {
        "message": "Room booked successfully"
    }


@router.get("/bookings")
def get_bookings(db: Session = Depends(get_db)):

    bookings = db.query(Booking).all()

    return bookings
@router.delete("/delete-booking/{booking_id}")
def delete_booking(
    booking_id: int,
    db: Session = Depends(get_db)
):

    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        return {
            "message": "Booking not found"
        }

    db.delete(booking)
    db.commit()

    return {
        "message": "Booking deleted successfully"
    }