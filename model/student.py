import random
import pandas as pd

class Student:
    def __init__(self, name, email, password):
        self.id       = str(random.randint(1, 999999)).zfill(6)
        self.name     = name
        self.email    = email
        self.password = password
        self.enrolement_list = {}
        self.average_mark = 0.0
        
    def __str__(self):
        data = {
            "ID": [self.id],
            "Name": [self.name],
            "Email": [self.email],
            "Enrolments": [len(self.enrolement_list)],
            "Average Mark": [self.average_mark],
        }
        df = pd.DataFrame(data)
        return df.to_string(index=False)

   