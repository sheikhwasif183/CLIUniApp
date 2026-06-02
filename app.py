from model.database import Database
from controller.admin_controller import AdminController
from controller.student_controller import StudentController
from controller.subject_controller import SubjectController
from GUI.login_window  import LoginWindow


class App:
    def __init__(self):
        self.db = Database()
        self.admin_controller = AdminController(self.db)
        self.student_controller = StudentController(self.db)
        self.subject_controller = SubjectController(self.db)

    def run(self):
        while True:
            choice = input("University System: (A)dmin, (S)tudent or X : ").strip().lower()
            #choice = input("University System: (A)dmin, (S)tudent, (G)UI or X : ").strip().lower()
            if choice == "x":
                print("Thank you")
                break
            match choice:
                case 'a':
                    self.admin_menu()
                case 's':
                    self.student_menu()
                case 'g':
                    LoginWindow()
                case _:
                    print("Unknown choice")

    def admin_menu(self):
        choice = ''
        while choice != 'x':
            choice = input("Admin System: (c)lear, (g)roup, (p)artition, (r)emove, (s)how, e(x)it : ").strip().lower()
            match choice:
                case 'c':
                    self.admin_controller.clear_file()
                case 'g':
                    self.admin_controller.group_students()
                case 'p':
                    self.admin_controller.partition_students()
                case 'r':
                    self.admin_controller.remove_student()
                case 's':
                    self.admin_controller.show_students()
                case 'x':
                    pass
                case _:
                    print("Unknown choice")

    def student_menu(self):
        choice = ''
        while choice != 'x':
            choice = input("Student System: (l)ogin, (r)egister, e(x)it : ").strip().lower()
            match choice:
                case 'l':
                    self._login_flow()
                case 'r':
                    self.student_controller.register()
                case 'x':
                    pass
                case _:
                    print("Unknown choice")

    def _login_flow(self):
        print("Student Sign In")
        email = input("Email:    ").strip()
        password = input("Password: ").strip()
        student = self.student_controller.login(email, password)
        if student:
            print(f"Welcome {student['name']}")
            self.student_course_menu(student['id'])
        else:
            print("Invalid credentials")

    def student_course_menu(self, sid):
        choice = ''
        while choice != 'x':
            choice = input("Student Course Menu: (c)hange PW, (e)nrol, (r)emove, (s)how, e(x)it : ").strip().lower()
            match choice:
                case 'c':
                    self.subject_controller.change_password(sid)
                case 'e':
                    self.subject_controller.enrol(sid)
                case 'r':
                    self.subject_controller.remove_subject(sid)
                case 's':
                    self.subject_controller.show_subjects(sid)
                case 'x':
                    pass
                case _:
                    print("Unknown choice")


if __name__ == "__main__":
    App().run()
