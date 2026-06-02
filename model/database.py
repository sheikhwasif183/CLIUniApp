import os
import json
from utils import DATA_FILE

class Database:
    def __init__(self):
        if not os.path.isfile(DATA_FILE):
            with open(DATA_FILE, 'w') as handler:
                json.dump({}, handler)

    def load(self):
        try:
            with open(DATA_FILE, 'r') as handler:
                return json.load(handler)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}

    def save(self, students):
        with open(DATA_FILE, 'w') as handler:
            json.dump(students, handler, indent=4)

    def clear(self):
        self.save({})

