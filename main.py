students = []

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    
    marks = float(input("Enter marks (out of 100): "))
    attendance = float(input("Enter attendance percentage: "))

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "attendance": attendance
        student = {
    "name": name,
    "roll_no": roll_no,
    "marks": marks,
    "attendance": attendance,
    "grade": (
        "A+" if marks >= 90 else
        "A" if marks >= 80 else
        "B" if marks >= 70 else
        "C" if marks >= 60 else
        "D" if marks >= 40 else
        "F"
    )
        "percentage": marks,
"status": "Pass" if marks >= 40 else "Fail"
        
}
    }

    students.append(student)
    print("Student added successfully!")

def view_students():
    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nStudent Details")
        print("Name:", student["name"])
        print("Roll Number:", student["roll_no"])
        print("Marks:", student["marks"])
        print("Attendance:", student["attendance"], "%")
        print("Grade:", student["grade"])
        print("Percentage:", student["percentage"], "%")
        print("Status:", student["status"])

def main():
    while True:
        print("\n===== ACADEMIC PROGRESS TRACKER =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Try again.")

if _name_ == "_main_":
    main()
