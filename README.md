# CLIUniApp – University Student Management System

## Overview

CLIUniApp is a Python-based university student management system developed as part of a software development assessment at the University of Technology Sydney.

The project includes:

* A **Command-Line Interface (CLI)** application for students and admins
* A **Graphical User Interface (GUI)** application for registered students
* Local file-based data storage using `students.data`
* Input validation and error handling
* Object-oriented programming using model and controller classes

The system allows students to register, log in, manage their subject enrolments, view marks and grades, and update their passwords. It also provides admin functionality for managing student records.

---

## Features

### Student System

Students can:

* Register using a valid university email address
* Log in using their registered credentials
* Change their password
* Enrol in a maximum of four subjects
* Remove an enrolled subject by subject ID
* View enrolled subjects with marks and grades

### Subject Enrolment System

Each enrolled subject includes:

* A randomly generated three-digit subject ID
* A randomly generated mark between `25` and `100`
* A calculated grade based on the generated mark

The student's average mark is recalculated whenever their enrolment changes.

### Admin System

Admins can:

* View all registered students
* Remove a student using their student ID
* Group students by grade
* Partition students into `PASS` and `FAIL` categories
* Clear all student records

### GUI Application

The standalone GUI application allows registered students to:

* Log in using their registered credentials
* View their enrolled subjects
* Enrol in subjects
* Receive validation and error messages

The GUI includes separate windows for login, enrolment, subject display, and exception handling.

---

## Validation Rules

### Email Format

A valid student email must end with:

```text
@university.com
```

Example:

```text
john.smith@university.com
```

### Password Format

A valid password must:

* Start with an uppercase letter
* Contain at least five letters
* End with at least three digits

Example:

```text
HelloWorld123
```

---

## Project Structure

```text
CLIUniApp/
│
├── README.md
├── requirements.txt
├── .gitignore
├── students.data
│
├── cli_uni_app.py
├── gui_uni_app.py
│
├── models/
│   ├── __init__.py
│   ├── student.py
│   ├── subject.py
│   └── database.py
│
├── controllers/
│   ├── __init__.py
│   ├── university_controller.py
│   ├── student_controller.py
│   ├── subject_controller.py
│   └── admin_controller.py
│
└── gui/
    ├── __init__.py
    ├── login_window.py
    ├── enrolment_window.py
    ├── subject_window.py
    └── exception_window.py
```

> Note: The actual file structure may vary depending on the final implementation.

---

## Technologies Used

* Python 3
* Object-Oriented Programming
* File-based data persistence
* Regular expressions for input validation
* Tkinter for the graphical user interface
* Git and GitHub for version control

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/sheikhwasif183/CLIUniApp.git
```

### 2. Open the project folder

```bash
cd CLIUniApp
```

### 3. Create a virtual environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS or Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

If the project only uses built-in Python libraries such as `tkinter`, `random`, `re`, and `pickle`, no additional packages may be required.

---

## Running the Application

### Run the CLI application

```bash
python cli_uni_app.py
```

### Run the GUI application

```bash
python gui_uni_app.py
```

---

## Data Storage

Student records are stored locally in:

```text
students.data
```

The application creates this file automatically if it does not already exist.

The file stores:

* Student ID
* Student name
* Student email
* Student password
* Enrolled subjects
* Subject marks
* Subject grades

Do not upload real student information to the repository.

---

## CLI Menu Options

### University System

```text
(A) Admin
(S) Student
(X) Exit
```

### Student System

```text
(l) Login
(r) Register
(x) Exit
```

### Student Course Menu

```text
(c) Change password
(e) Enrol in a subject
(r) Remove a subject
(s) Show enrolled subjects
(x) Exit
```

### Admin System

```text
(c) Clear database
(g) Group students
(p) Partition students
(r) Remove student
(s) Show all students
(x) Exit
```



## Important Notes

* A student can enrol in a maximum of four subjects.
* Student IDs are randomly generated as six-digit values.
* Subject IDs are randomly generated as three-digit values.
* Subject marks are randomly generated between `25` and `100`.
* Student and subject records are read from and written to `students.data`.
* The repository should remain private while the assessment is being marked.

---

## Licence

This repository is for educational purposes only. No open-source licence has been applied.
