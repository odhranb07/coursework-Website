from sqlalchemy import Select, func
from sqlalchemy.orm import Session
from models import member, bookings, classes, engine

with Session(engine) as session:
    selected_member = session.get(member, 10)
    print(selected_member.name, "has", len(selected_member.bookings), "bookings")
    for booking in selected_member.bookings:
        print("", booking.id, booking.class_id, booking.attended)

    stmt = Select(member).where(member.membership == 'Student').order_by(member.joined_on)
    for m in session.scalars(stmt):
        print(m.name, m.joined_on)