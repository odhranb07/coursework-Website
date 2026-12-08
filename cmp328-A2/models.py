from sqlalchemy import Boolean, create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()
pass

class member(Base):
    __tablename__ = 'members'
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    email = Column(String(200), unique=True)
    phone = Column(String(20),nullable=False)
    membership = Column(String(100), nullable=False)
    joined_on = Column(String(10), nullable=False)

    classes = relationship("classes", back_populates="members",cascade="all, delete-orphan")
    bookings = relationship("bookings", back_populates="member", cascade="all, delete-orphan")

    def __repr__(self):
     return f"<member(name='{self.name}', email='{self.email}', membership='{self.membership}', joined_on='{self.joined_on}')>"

class classes(Base):
    __tablename__ = 'classes'
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    day = Column(String(20), nullable=False)
    start_time = Column(String(100), nullable=False)
    room = Column(String(100), nullable=False)
    capacity = Column(Integer, nullable=False)
    instructor = Column(String(200), nullable=False)
    level = Column(String(25), nullable=False, default="Beginner")

    members_id = Column(Integer, ForeignKey('members.id'))
    members = relationship("member", back_populates="classes")
    bookings = relationship("bookings", back_populates="classes")

    def __repr__(self):
        return f"<classes(name='{self.name}', day='{self.day}', start_time='{self.start_time}', room='{self.room}', capacity='{self.capacity}', instructor='{self.instructor}', level='{self.level}')>"

class bookings(Base):
    __tablename__ = 'bookings'
    id = Column(Integer, primary_key=True)
    member_id = Column(Integer, ForeignKey('members.id'), nullable=False)
    class_id = Column(Integer, ForeignKey('classes.id'), nullable=False)
    class_date = Column(String(10), nullable=False)
    attended = Column(Boolean, nullable=True)

    member = relationship("member", back_populates="bookings")
    classes = relationship("classes", back_populates="bookings")

    def __repr__(self):
        return f"<bookings(booking_id='{self.booking_id}', member_id='{self.member_id}', class_id='{self.class_id}', class_date='{self.class_date}', attended='{self.attended}')>"

engine = create_engine('sqlite:///gym.db')