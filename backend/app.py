
from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

# Store student records in the main project folder
DATA_FILE = os.path.join(
    os.path.dirname(__file__), "..", "students.json"
)

def load_students():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []

def save_students(students):
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)

# Allow frontend requests
@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    return response

# Home route
@app.route("/")
def home():
    return jsonify({
        "message": "Academic Progress Tracker API is running!"
    })

# View all students
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(load_students())

# Add a student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid student data"}), 400

    name = str(data.get("name", "")).strip()
    roll_no = str(data.get("roll_no", "")).strip()

    if not name or not roll_no:
        return jsonify({"error": "Name and roll number are required"}), 400

    try:
        marks = float(data.get("marks"))
        attendance = float(data.get("attendance"))
    except (TypeError, ValueError):
        return jsonify({"error": "Marks and attendance must be numbers"}), 400

    if not 0 <= marks <= 100 or not 0 <= attendance <= 100:
        return jsonify({"error": "Marks and attendance must be between 0 and 100"}), 400

    students = load_students()

    if any(s["roll_no"] == roll_no for s in students):
        return jsonify({"error": "Roll number already exists"}), 409

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "attendance": attendance
    }

    students.append(student)
    save_students(students)

    return jsonify({
        "message": "Student added successfully",
        "student": student
    }), 201

# Update a student
@app.route("/students/<roll_no>", methods=["PUT"])
def update_student(roll_no):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid update data"}), 400

    students = load_students()

    for student in students:
        if student["roll_no"] == roll_no:
            if "name" in data:
                name = str(data["name"]).strip()
                if not name:
                    return jsonify({"error": "Name cannot be empty"}), 400
                student["name"] = name

            for field in ["marks", "attendance"]:
                if field in data:
                    try:
                        value = float(data[field])
                    except (TypeError, ValueError):
                        return jsonify({"error": field + " must be a number"}), 400

                    if not 0 <= value <= 100:
                        return jsonify({"error": field + " must be between 0 and 100"}), 400

                    student[field] = value

            save_students(students)
            return jsonify({
                "message": "Student updated successfully",
                "student": student
            })

    return jsonify({"error": "Student not found"}), 404

# Delete a student
@app.route("/students/<roll_no>", methods=["DELETE"])
def delete_student(roll_no):
    students = load_students()

    updated_students = [
        student for student in students
        if student["roll_no"] != roll_no
    ]

    if len(updated_students) == len(students):
        return jsonify({"error": "Student not found"}), 404

    save_students(updated_students)

    return jsonify({"message": "Student deleted successfully"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
