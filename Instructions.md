# CLIUniApp

The CLIUniApp program is composed of 9 scripts:
-   main.py 
-   app.py
-   utils.py
model:
-   database.py 
-   student.py 
-   subject.py 
controller:
-   admin_controller.py 
-   student_controller.py 
-   subject_cntroller.py 


the aim of this program is to offer access to two interactive subsystems for students and admins separately. CLIUniApp stores students’ data into a local file students.data, with all CRUD operations interacting with this file.

## The model script:
The model has:

*   Database class:
    *   function to read from student.data file - load()
    *   function to write to student.data file - save()
    *   function to clear everything from student.data file - clear()
*   The Student class:
    *   Student has 4 fields:
        *   id - a randomly generated 6-digit number 
        *   name 
        *   email 
        *   password 
        *   enrolement_list 
        *   average_mark 
    *   Student overrides the `__str__()` to display the object data in rows as:  ID       Name        Email              Enrolments     Average Mark
                                                                                123456  Tasnuba tas.nuba@university.com        0           0.0
*   The Subject class:
    *   Subject has 4 fields:
        *   id - a randomly generated 3-digit number 
        *   mark - a randomly generated mark between 30 and 100
        *   grade - auto-calculated from mark
    *   Subject has a function get_grade to determine the grade based on the mark
    *   Subject overrides the `__str__()` to display the object as: "[Subject :: 123 --  mark  =  87  -- grade =  HD]"


## The controller script:
The controller has:
*   The AdminController class
    *   AdminController has 2 fields:
        *   db - Database instance
        *   students -  Database records
    *   AdminController has a function to show all students - show_students()
    *   AdminController has a function to group students by grade - group_students()
    *   AdminController has a function to partition students to PASS/FAIL - partition_students()
    *   AdminController has a function to remove a student by ID - remove_student()
    *   AdminController has a function to clear all data from students.data - clear_file()
*   The StudentController class
    *   StudentController has 2 fields:
        *   db - Database instance
        *   students -  Database records
    *   StudentController has a function to register - register()
    *   StudentController has a function to login - login()
*   The SubjectController class
    *   SubjectController has 2 fields:
        *   db - Database instance
        *   students -  Database records
    *   SubjectController has a function to show all the enrolled subjects with their marks and grade- show_subjects()
    *   SubjectController has a function to enrol in a subject. A student can enrol in a maximum of four (4) subjects. - enrol()
    *   SubjectController has a function to remove a subject from the enrolment list by ID - remove_subject()
    *   SubjectController has a function to change the password - change_password()
    *   SubjectController has a function to get the enrolement list from database - get_enrolements() 
    *   SubjectController has a function to calculate average mark - calculate_average_mark()

## The utils script:
The utils has:

*   constant variables related to path - BASE, DATA_FILE
*   constant variables for regular expression of email and password format - EMAIL_RE, PASSWORD_RE 
*   constant variable for enrolment limit - MAX_SUBJECTS

## The app script:
The APP class:
*   APP has 4 fields:
    *   db - Database instance
    *   admin_controller -  AdminController instance
    *   student_controller -  StudentController instance
    *   subject_controller -  SubjectController instance

*   APP has a function run() to show the main menu that offers the following choices
    -   a: admin system
    -   s: student system
    -   g: launch gui
*   APP has a function admin_menu() to show the admin system menu that offers the following choices
    -   c: clear file
    -   g: group students by grade
    -   p: partition students by pass/fail
    -   r: remove a student 
    -   s: show all students
*   APP has a function student_menu() to show the student system menu that offers the following choices
    -   l: login
    -   r: register
*   APP has a function student_course_menu() to show the enrolment system menu that offers the following choices
    -   c: change password
    -   e: enrol
    -   r: remove a subject
    -   s: show all subjects
*   APP has a function to initiate login - login()
*   APP has a function launch gui - launch_gui()


## The main script:
*   This script starts the CLIUniApp by creating an instance of the main App class and running it.



## Requirements

- **Python**: Version 3.x (tested with Python 3.10+)
- **Libraries**:
  - `pandas` (Install using `pip3 install pandas`)

> Note: The project also uses standard Python libraries like `json`, `os`, `re`, `random`, and `tkinter`, which do not require separate installation.



## Command to Run the program

- python3 main.py
        OR
- python3 -m main


## Command to Run the unit tests

- python3 -m unittest tests/test_subject.py 
- python3 -m unittest tests/test_admin.py
- python3 -m unittest tests/test_student.py



## Contribution 

- `Tasnuba Sraboni` ID-25955422
    - The Subject Enrolment System
    - Code refactoring and organization 
    - Documentation

- `Bishal Sarker` ID-25734839 &  `Sheikh Wasif` ID-25549611
    - The University System
    - The Student System

- `Elyse Tran` ID-25754589 
    - The Admin System
    - Unit tests








