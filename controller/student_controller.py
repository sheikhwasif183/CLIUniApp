from model.student import Student
from utils import EMAIL_RE, PASSWORD_RE

class StudentController:
    def __init__(self, db):
        self.db = db
        self.students = self.db.load()

    def register(self):
        self.students = self.db.load()
        print("Student Sign Up")
        while True:
            email = input("Email: ").strip()
            if not EMAIL_RE.match(email):
                print("Incorrect email format")      
            else:
                break       
        while True:
            password = input("Password: ").strip()
            if not PASSWORD_RE.match(password):
                print("Incorrect password format")          
            else:
                break 
        print("email and password formats acceptable")
         
        for student in self.students.values():
            if student["email"] == email:
                print(f"Student {student['name']} already exists")
                return
        
        name = input("Name: ")
        student = Student(name, email, password)
        self.students[student.id]={
            "id": student.id,
            "name": student.name,
            "email": student.email,
            "password": student.password,
            "enrolement_list": student.enrolement_list,
            "average_mark": student.average_mark    
        }
        self.db.save(self.students)
        print(f"Enrolling student {student.name}") 

    def login(self, email, password):
        self.students = self.db.load()
        while True:
            if not EMAIL_RE.match(email) or not PASSWORD_RE.match(password):
                print("Incorrect email or password format")   
                email = input("Email: ").strip()  
                password = input("Password: ").strip() 
            else:
                break       
        print("email and password formats acceptable")        
        for student in self.students.values():
            if student["email"] == email:
                if student["password"] == password:       
                    return student           
        return None

