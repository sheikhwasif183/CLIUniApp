import unittest
from controller.student_controller import StudentController
from model.student import Student

class test_student_DB:
    def __init__(self, students=None):
        self.students = students or {}

    def load(self):
        return self.students

    def save(self, students):
        self.students = students

class TestStudentController(unittest.TestCase):
    def setUp(self):
        self.db = test_student_DB()
        self.ctrl = StudentController(self.db)

    def tearDown(self):
        if 'input' in __builtins__:
            del __builtins__['input']

    def test_register_with_invalid_then_valid_email_and_password(self):
        inputs = iter([
            'invalidemail',                   
            'jane.doe@university.com',   
            'invalidpassword',                
            'Jannedoe123',   
            'Jane Doe'            
        ])
        __builtins__['input'] = lambda _: next(inputs)
        self.ctrl.register()
        self.assertEqual(len(self.db.students), 1)
        student = next(iter(self.db.students.values()))
        self.assertEqual(student['email'], 'jane.doe@university.com')

    def test_register_duplicate_email(self):
        existing = Student('John', 'john.smith@university.com', 'PassWord123')
        self.db.students = {existing.id: existing.__dict__}
        inputs = iter([
            'john.smith@university.com',
            'PassWord123'
        ])
        __builtins__['input'] = lambda _: next(inputs)
        self.ctrl.register()
        self.assertEqual(len(self.db.students), 1)

    def test_login_success(self):
        existing = Student('Sam', 'sam.jones@university.com', 'Samjoness123')
        self.db.students = {existing.id: existing.__dict__}
        user = self.ctrl.login('sam.jones@university.com', 'Samjoness123')
        self.assertIsNotNone(user)
        self.assertEqual(user['email'], 'sam.jones@university.com')

    def test_login_reprompts_on_bad_email_then_succeeds(self):
        student = Student('Lucy', 'lucy.lu@university.com', 'Lucyluu123')
        self.db.students = {student.id: student.__dict__}
        inputs = iter([
            'lucy.lu@university.com', 
            'Lucyluu123'           
        ])
        __builtins__['input'] = lambda _: next(inputs)
        user = self.ctrl.login('lucy.lu.gmailcom', 'Lucyluu123')
        self.assertIsNotNone(user)
        self.assertEqual(user['name'], 'Lucy')
    
    def test_login_reprompts_on_bad_password_then_succeeds(self):
        student = Student('Lucy', 'lucy.lu@university.com', 'Lucyluu123')
        self.db.students = {student.id: student.__dict__}
        inputs = iter([
            'lucy.lu@university.com', 
            'Lucyluu123'             
        ])
        __builtins__['input'] = lambda _: next(inputs)
        user = self.ctrl.login('lucy.lu@university.com', 'Lucylu')
        self.assertIsNotNone(user)
        self.assertEqual(user['name'], 'Lucy')


    def test_login_wrong_credentials(self):
        student = Student('Max', 'max.well@university.com', 'PassMe123')
        self.db.students = {student.id: student.__dict__}
        inputs = iter([
            'max.well@university.com',  
            'PassMe456'             
        ])
        __builtins__['input'] = lambda _: next(inputs)
        user = self.ctrl.login('max.well@university.com', 'WrongPass')
        self.assertIsNone(user)

if __name__ == '__main__':
    unittest.main()