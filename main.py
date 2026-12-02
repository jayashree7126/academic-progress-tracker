import json
import os

FILE_NAME = "students.json"


def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read saved records. Starting with an empty list.")
    return []


students = load_students()


def save_students():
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
    else:
        return "F"


def get_number(prompt, minimum, maximum):
    while True:
        try:
            value = float(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Please enter a value from {minimum} to {maximum}.")
        except ValueError:
            print("Please enter a valid number.")


def add_student():
    print("\n--- Add Student ---")
    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()

    if not name or not roll_no:
        print("Name and roll number cannot be empty.")
        return

    if any(s["roll_no"] == roll_no for s in students):
        print("That roll number already exists.")
        return

    marks = get_number("Enter marks (out of 100): ", 0, 100)
    attendance = get_number("Enter attendance percentage: ", 0, 100)

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "attendance": attendance
    }

    students.append(student)
    save_students()
    print("Student added successfully!")


def view_students():
    print("\n--- Student Records ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        marks = student["marks"]
        percentage = marks
        grade = calculate_grade(marks)

        print("\nName:", student["name"])
        print("Roll Number:", student["roll_no"])
        print("Marks:", marks, "/ 100")
        print("Percentage:", percentage, "%")
        print("Grade:", grade)
        print("Attendance:", student["attendance"], "%")


def search_student():
    roll_no = input("Enter roll number to search: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nStudent found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll_no"])
            print("Marks:", student["marks"])
            print("Grade:", calculate_grade(student["marks"]))
            print("Attendance:", student["attendance"], "%")
            return

    print("Student not found.")


def update_student():
    roll_no = input("Enter roll number to update: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print("Leave a field blank to keep its current value.")

            name = input("New name: ").strip()
            if name:
                student["name"] = name

            marks = input("New marks: ").strip()
            if marks:
                try:
                    marks_value = float(marks)
                    if 0 <= marks_value <= 100:
                        student["marks"] = marks_value
                    else:
                        print("Invalid marks. Keeping old value.")
                except ValueError:
                    print("Invalid marks. Keeping old value.")

            attendance = input("New attendance: ").strip()
            if attendance:
                try:
                    attendance_value = float(attendance)
                    if 0 <= attendance_value <= 100:
                        student["attendance"] = attendance_value
                    else:
                        print("Invalid attendance. Keeping old value.")
                except ValueError:
                    print("Invalid attendance. Keeping old value.")

            save_students()
            print("Student record updated!")
            return

    print("Student not found.")


def delete_student():
    roll_no = input("Enter roll number to delete: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            confirm = input("Are you sure? (yes/no): ").strip().lower()

            if confirm == "yes":
                students.remove(student)
                save_students()
                print("Student record deleted.")
            else:
                print("Deletion cancelled.")
            return

    print("Student not found.")


def main():
    while True:
        print("\n===== ACADEMIC PROGRESS TRACKER =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank you for using Academic Progress Tracker!")
            break
        else:
            print("Invalid choice. Please choose 1 to 6.")


if __name__ == "__main__":
    main()
