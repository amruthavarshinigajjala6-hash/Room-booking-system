from sqlalchemy import Column, Integer, String
from app.database import Base

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)

    user_email = Column(String(100))
    room_number = Column(String(50))

    check_in = Column(String(50))
    check_out = Column(String(50))