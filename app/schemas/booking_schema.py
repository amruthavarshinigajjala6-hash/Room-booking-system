from pydantic import BaseModel

class BookingCreate(BaseModel):
    user_email: str
    room_number: str
    check_in: str
    check_out: str