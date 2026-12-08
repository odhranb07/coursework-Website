from flask import Flask , request, render_template,redirect
from sqlalchemy import Select , func
from sqlalchemy.orm import Session
from models import member as member, classes, bookings, engine

app =Flask(__name__)

def member_dict(member):
    return {
        "id": member.id,
        "name": member.name,
        "email": member.email,
        "phone": member.phone,
        "membership_type": member.membership,
        "joined_on": member.joined_on,
    }

def classes_dict(classes):
    return {
        "id": classes.id,
        "name": classes.name,
        "day": classes.day,
        "start_time": classes.start_time,
        "room": classes.room,
        "capacity": classes.capacity,
        "instructor": classes.instructor
    }

def bookings_dict(bookings):
    return {
        "id": bookings.id,
        "member_id": bookings.member_id,
        "class_id": bookings.class_id,
        "class_date": bookings.class_date,
        "attended": bookings.attended
    }
#api query 1
@app.get("/api/members")
def list_member():
    with Session(engine) as session:
        stmt = Select(member).order_by(member.name)
        result = []
        for m in session.scalars(stmt):
            result.append(member_dict(m))
        return result
#api query 2
@app.get("/api/members/<int:member_id>")
def get_member(member_id):
    with Session(engine) as session:
        m = session.get(member, member_id)
        if m is None:
            return {"error": "Member not found"}, 404
        return member_dict(m)

@app.get("/api/members/<int:member_id>/bookings")
def get_member_bookings(member_id):
    with Session(engine) as session:
        m = session.get(member, member_id)
        if m is None:
            return {"error": "Member not found"}, 404

        result = []
        for b in m.bookings:
            result.append(bookings_dict(b))
        return result
#api query 4
@app.post("/api/members")
def add_member():
    data = request.get_json()

    with Session(engine) as session:
        new_member = member(
            name=data["name"],
            email=data["email"],
            phone=data["phone"],
            membership=data["membership_type"],
            joined_on=data["joined_on"]
        )

        session.add(new_member)
        session.commit()

        return member_dict(new_member), 201

#api query 5
@app.put("/api/members/<int:member_id>")
def update_member(member_id):
    data = request.get_json()

    with Session(engine) as session:
        m = session.get(member, member_id)

        if m is None:
            return {"error": "Member not found"}, 404

        m.name = data["name"]
        m.email = data["email"]
        m.phone = data["phone"]
        m.membership = data["membership_type"]
        m.joined_on = data["joined_on"]

        session.commit()

        return member_dict(m)

#api query 6
@app.delete("/api/members/<int:member_id>")
def delete_member(member_id):
    with Session(engine) as session:
        m = session.get(member, member_id)

        if m is None:
            return {"error": "Member not found"}, 404

        session.delete(m)
        session.commit()

        return "", 204

@app.get("/members")
def view_member():
    with Session(engine) as session:
        stmt = Select(member).order_by(member.name)
        members = session.scalars(stmt).all()
        return render_template("members.html", members=members)

@app.get("/members/add")
def add_member_page():
    return render_template("add_member.html")

@app.post("/members/add")
def add_member_form():
    with Session(engine) as session:
        new_member = member(
            name=request.form["name"],
            email=request.form["email"],
            phone=request.form["phone"],
            membership=request.form["membership_type"],
            joined_on=request.form["joined_on"]
        )

        session.add(new_member)
        session.commit()

    return redirect("/members")

@app.get("/members/<int:member_id>")
def view_member_details(member_id):
    with Session(engine) as session:
        m = session.get(member, member_id)

        if m is None:
            return "Member not found", 404

        return render_template("members_details.html", member=m)

@app.get("/members/<int:member_id>/bookings")
def view_member_bookings(member_id):
    with Session(engine) as session:
        m = session.get(member, member_id)

        if m is None:
            return "Member not found", 404

        return render_template("member_bookings.html", member=m, bookings=m.bookings)
    
@app.get("/members/<int:member_id>/edit")
def edit_member_page(member_id):
    with Session(engine) as session:
        m = session.get(member, member_id)

        if m is None:
            return "Member not found", 404

        return render_template("edit_member.html", member=m)

@app.post("/members/<int:member_id>/edit")
def edit_member_form(member_id):
    with Session(engine) as session:
        m = session.get(member, member_id)

        if m is None:
            return "Member not found", 404

        m.name = request.form["name"]
        m.email = request.form["email"]
        m.phone = request.form["phone"]
        m.membership = request.form["membership_type"]
        m.joined_on = request.form["joined_on"]

        session.commit()

    return redirect("/members")

@app.post("/members/<int:member_id>/delete")
def delete_member_form(member_id):
    with Session(engine) as session:
        m = session.get(member, member_id)

        if m is None:
            return "Member not found", 404

        session.delete(m)
        session.commit()

    return redirect("/members")
#change requst for classes
@app.get("/classes")
def view_classes():
    with Session(engine) as session:
        stmt = Select(classes).order_by(classes.name)
        all_classes = session.scalars(stmt).all()

        return render_template("classes.html", classes=all_classes)
#edit classes level
@app.post("/classes/<int:class_id>/level")
def update_class_level(class_id):
    with Session(engine) as session:
        gym_class = session.get(classes, class_id)

        if gym_class is None:
            return "Class not found", 404

        gym_class.level = request.form["level"]
        session.commit()

    return redirect("/classes")

