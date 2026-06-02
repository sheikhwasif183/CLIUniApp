class AdminController:
    def __init__(self, db):
        self.db = db
        self.students = self.db.load()
        
    def show_students(self):
        self.students = self.db.load()
        if len(self.students) > 0:
            print("Student List")     
            for student in self.students.values():
                print(f"{student['name']:16} ::  {student['id']:4}  -->  Email: {student['email']}")
        else:
              print("     <Nothing to Display>")
            
    def group_students(self):
        self.students = self.db.load()
        if len(self.students) < 1:
            print("     <Nothing to Display>")
            return
        print("Grade Grouping")     
        group = {}
        for student in self.students.values():
            name = student["name"]
            student_id = student["id"]
            enrolments = student.get("enrolement_list", {})
            for subject in enrolments.values():
                grade = subject["grade"]
                mark = subject["mark"]
                subject_id = subject["id"]
                student_info = f"[{name:16} : :  {student_id}   -->   GRADE:  {grade:2} -  MARK:  {mark:.2f} - SUBJECT: {subject_id}]"
                if grade not in group:
                    group[grade] = []
                group[grade].append(student_info)
        for grade, entries in group.items():
            print(f"{grade}    -->   ")
            for entry in entries:
                print(f"    {entry}")
                
    def partition_students(self):
        self.students = self.db.load()
        print("PASS/FAIL Partition")   
        grouped = {
            "PASS": [],
            "FAIL": []
        }
        for student in self.students.values():
            name = student["name"]
            student_id = student["id"]
            average = student.get("average_mark", 0.0)
            student_info = f"[{name:16} : : {student_id}   -->    AVERAGE MARK:  {average:.2f}]"
            if average >= 50:
                grouped["PASS"].append(student_info)
            else:
                grouped["FAIL"].append(student_info)
        for category, entries in grouped.items():
            print(f"{category} -->")
            if entries:
                for entry in entries:
                    print(f"    {entry}")
            else:
                print("    []")
                
    def remove_student(self):
        self.students = self.db.load()
        id = input("Remove by ID: ").strip()
        if str(id) in self.students:
            del self.students[str(id)]   
            self.db.save(self.students) 
            print(f"Removing Student {id} account")
        else:
            print(f"Student {id} does not exist")
            
    def clear_file(self):
        self.students = self.db.load()
        print("Clearing students database")
        confirm = input("Are you sure you want to clear the database (Y)ES/(N)O: ")
        if confirm in ['y','yes']:
            self.db.clear()
            print("Students data cleared")
            return
        elif confirm in ('n', 'no'):
            return
        else:
            print("Invalid input. Please type '((Y)es' or '(N)o'.")
        
        
        
        
        
     
   

   
