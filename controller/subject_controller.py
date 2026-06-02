from model.subject import Subject
from utils import PASSWORD_RE, MAX_SUBJECTS

class SubjectController:
    def __init__(self, db):
        self.db = db
        self.students = self.db.load()
        
    def get_enrolements(self, id):
        if id in self.students:
            return self.students[id].get("enrolement_list", {})
        else:
            print("No student found with that ID.")
            return {}
                    
    def calculate_average_mark(self, id):
        enrolments = self.get_enrolements(id)
        if not enrolments:
            average = 0.0
        else:
            total = sum(subject['mark'] for subject in enrolments.values())
            average = total / len(enrolments)
        self.students[id]['average_mark'] = round(average, 2)
        
    def enrol(self, id):
        self.students = self.db.load()
        enrolments = self.get_enrolements(id)
        if len(enrolments) < MAX_SUBJECTS:
            new_subject = Subject()
            if new_subject.id in enrolments:
                print(f"Subject {new_subject.id} is already enrolled.")
                return
            else:
                enrolments[new_subject.id] = {
                "id": new_subject.id,
                "mark": new_subject.mark,
                "grade": new_subject.grade
            } 
            self.calculate_average_mark(id) 
            self.db.save(self.students) 
            print(f"Enrolling in Subject-{new_subject.id}")
            count = len(self.get_enrolements(id))
            print(f"You are now enrolled in {count} out of {MAX_SUBJECTS} subjects")             
        else: print(f"Students are allowed to enrol in {MAX_SUBJECTS} subjects only")
        
    def remove_subject(self, id):
        self.students = self.db.load()
        subject_id = input("Remove Subject by ID: ").strip()
        enrolments = self.get_enrolements(id)
        if str(subject_id) in enrolments:
            del enrolments[str(subject_id)]
            self.calculate_average_mark(id) 
            self.db.save(self.students) 
            print(f"Droping Subject-{subject_id}")
            count = len(self.get_enrolements(id))
            print(f"You are now enrolled in {count} out of {MAX_SUBJECTS} subjects")    
        else: 
            print(f"Subject-{subject_id} not found in enrolment list.")
            
    def show_subjects(self, id):
        self.students = self.db.load()
        enrolments = self.get_enrolements(id)
        count = len(enrolments)
        print(f"Showing {count} subjects")
        if count > 0:
            for subject_id, subject_data in enrolments.items():
                print(f"[ Subject :: {subject_id:4} --  mark = {subject_data['mark']:2} -- grade = {subject_data['grade']:2}]")
        
    def change_password(self, id):
        self.students = self.db.load()
        if id not in self.students:
            print(f"Student ID - {id} not found.")
            return
        print("Updating Password")
        while True:
            new_password = input("New Password: ").strip()     
            if not PASSWORD_RE.match(new_password):
                print("Password does not match the required pattern - try again")
            else:
                break
        while True:
            confirm_password = input("Confirm Password: ").strip()
            if new_password != confirm_password:
                print("Password does not match - try again.")
            else:
                break
        self.students[id]['password'] = new_password
        self.db.save(self.students)
        print("Password updated successfully!")
        
    
    
    
    