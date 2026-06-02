import random as ran 

class Subject:
    def __init__(self):
        self.id = str(ran.randint(100,999))
        self.mark = ran.randint(30,100)
        self.grade = self.get_grade(self.mark)
        
    def get_grade(self,mark):
        if mark >= 85:
            grade = 'HD'
        elif mark >= 75:
            grade = 'D'
        elif mark >= 65:
            grade = 'C'
        elif mark >= 50:
            grade = 'P'
        else:
            grade = 'Z'
        return grade
        
    def __str__(self) -> str:
        return f'[Subject :: {self.ID:12} --  mark  = {self.mark:4} -- grade = {self.grade:4}]'