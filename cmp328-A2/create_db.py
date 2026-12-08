import json
from sqlalchemy import Select
from sqlalchemy.orm import Session
from models import member, classes, Base, engine, bookings

Base.metadata.create_all(engine)

with open('gym.json', encoding='utf-8') as f:
    data = json.load(f)["data"]

    with Session(engine) as session:
        if session.scalars(Select(member)).first() is None:
            session.add_all([member(**row) for row in data["members"]])
            session.add_all([classes(**row) for row in data["classes"]])
            session.add_all([bookings(**row) for row in data["bookings"]])
            session.commit()
            print("database created:",len(data["members"]),"members,",len(data["classes"]),"classes and",
                  len(data["bookings"]),"bookings,")
        else:
            print("database already has members")



            
