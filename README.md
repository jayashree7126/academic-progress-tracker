# Academic Progress Tracker

## 1. Project Overview

The Academic Progress Tracker is a Python-based web application developed to manage and monitor student academic performance. It helps maintain student records, track marks and attendance, and perform student record management operations through a simple user interface.

## 2. Objectives

- Maintain student information digitally.
- Monitor student marks and attendance.
- Add, view, update and delete student records.
- Validate student information.
- Store student records in JSON format.
- Provide an easy-to-use web interface.

## 3. Features and Functionality

### Student Management
- Add new student records.
- View all registered students.
- Update existing student information.
- Delete student records.

### Academic Performance Tracking
- Store student marks.
- Maintain attendance percentages.
- Validate marks and attendance values between 0 and 100.

### Data Validation
- Check required student name and roll number.
- Prevent duplicate roll numbers.
- Validate numerical values.
- Display error messages for invalid data.

### Data Storage
- Store student records in a JSON file.
- Load existing student records.
- Save updated records automatically.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Backend web framework and API |
| HTML | Web page structure |
| CSS | User interface styling |
| JavaScript | Frontend functionality |
| JSON | Student data storage |
| Git and GitHub | Version control and project hosting |

## 5. Project Architecture

The project contains three main parts:

- **Frontend:** Provides the user interface using HTML, CSS and JavaScript.
- **Backend:** Uses Python and Flask to process student information and API requests.
- **Data Storage:** Uses a JSON file to store student records.

## 6. API Endpoints

| Method | Endpoint | Function |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/students` | View all students |
| POST | `/students` | Add a student |
| PUT | `/students/<roll_no>` | Update a student |
| DELETE | `/students/<roll_no>` | Delete a student |

## 7. Project Folder Structure

```text
academic-progress-tracker/
│
├── backend/
│   └── app.py
│
├── frontend/
│   └── index.html
│
├── templates/
│   └── index.html
│
├── main.py
├── main_backup.py
├── students.json
├── requirements.txt
├── README.md
└── .gitignore
```

## 8. Installation and Execution

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project folder

```bash
cd academic-progress-tracker-development
```

### Step 3: Install dependencies

```bash
py -m pip install -r requirements.txt
```

### Step 4: Run the Flask backend

```bash
py backend/app.py
```

### Step 5: Open the application

Open the frontend using the appropriate local server or browser setup.

## 9. Error Handling

The application handles:
- Missing student information.
- Invalid marks and attendance.
- Duplicate roll numbers.
- Invalid JSON data.
- Missing student records.

## 10. Future Enhancements

- Student login and authentication.
- Teacher dashboard.
- Graphical academic performance reports.
- Relational database integration.
- Export student reports.

## 11. Conclusion

The Academic Progress Tracker provides a simple way to manage student academic information. It demonstrates Python programming, Flask API development, frontend integration, data validation, JSON storage and GitHub version control.