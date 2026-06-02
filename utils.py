import os
import re

# Path
BASE = os.path.dirname(__file__)
DATA_FILE = os.path.join(BASE, 'students.data')

# Regular expression
EMAIL_RE = re.compile(r'^[a-z]+\.[a-z]+@university\.com$')
PASSWORD_RE    = re.compile(r'^[A-Z][a-zA-Z]{4,}\d{3,}$')

# Enrolment limit
MAX_SUBJECTS = 4