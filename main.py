
from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

FILE_NAME = "students.json"


def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    return "F"


@app.route("/")
def home():
    students = load_students()
    return render_template(
        "index.html",
        students=students,
        total=len(students)
    )


@app.route("/add", methods=["POST"])
def add_student():
    students = load_students()

    name = request.form.get("name", "").strip()
    roll_no = request.form.get("roll_no", "").strip()

    try:
        marks = float(request.form.get("marks", ""))
        attendance = float(request.form.get("attendance", ""))
    except ValueError:
        return "Enter valid marks and attendance.", 400

    if not name or not roll_no:
        return "Name and roll number are required.", 400

    if not (0 <= marks <= 100 and 0 <= attendance <= 100):
        return "Marks and attendance must be between 0 and 100.", 400

    if any(s["roll_no"] == roll_no for s in students):
        return "Roll number already exists.", 400

    students.append({
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "attendance": attendance
    })

    save_students(students)
    return redirect(url_for("home"))


@app.route("/update/<roll_no>", methods=["POST"])
def update_student(roll_no):
    students = load_students()

    for student in students:
        if student["roll_no"] == roll_no:
            name = request.form.get("name", "").strip()
            if name:
                student["name"] = name

            try:
                marks = float(request.form.get("marks", student["marks"]))
                attendance = float(request.form.get("attendance", student["attendance"]))
            except ValueError:
                return "Enter valid numbers.", 400

            if not (0 <= marks <= 100 and 0 <= attendance <= 100):
                return "Marks and attendance must be between 0 and 100.", 400

            student["marks"] = marks
            student["attendance"] = attendance
            save_students(students)
            break

    return redirect(url_for("home"))


@app.route("/delete/<roll_no>", methods=["POST"])
def delete_student(roll_no):
    students = load_students()
    students = [s for s in students if s["roll_no"] != roll_no]
    save_students(students)
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
