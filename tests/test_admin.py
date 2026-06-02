import unittest
from controller.admin_controller import AdminController

class test_admin_DB:
    def __init__(self, students=None):
        self.students = students or {}

    def load(self):
        return self.students

    def save(self, students):
        self.students = students

    def clear(self):
        self.students.clear()

class TestAdminController(unittest.TestCase):
    def setUp(self):
        self.db = test_admin_DB()
        self.ctrl = AdminController(self.db)

    def tearDown(self):
        if 'input' in __builtins__:
            del __builtins__['input']

    def test_show_students_empty(self):
        self.db.students = {}
        self.assertIsNone(self.ctrl.show_students())

    def test_show_students_nonempty(self):
        self.db.students = {
            '000001': {'id': '000001', 'name': 'Alice', 'email': 'alice.smith@university.com'},
            '000002': {'id': '000002', 'name': 'Bob',   'email': 'bob.jones@university.com'},
            '000003': {'id': '000003', 'name': 'Carol', 'email': 'carol.lee@university.com'}
        }
        self.assertIsNone(self.ctrl.show_students())

    def test_group_students_empty(self):
        self.db.students = {}
        self.assertIsNone(self.ctrl.group_students())

    def test_group_students_nonempty_include_empty_enrolment(self):
        self.db.students = {
            '000001': {
                'id': '000001',
                'name': 'Alice',
                'enrolement_list': {
                    '101': {'id': '101', 'grade': 'P', 'mark': 55.0},
                    '102': {'id': '102', 'grade': 'P', 'mark': 65.0},
                }
            },
            '000002': {
                'id': '000002',
                'name': 'Jamie',
                'enrolement_list': {}
            },
            '000003': {
                'id': '000003',
                'name': 'Bob',
                'enrolement_list': {
                    '103': {'id': '103', 'grade': 'D', 'mark': 80.0}
                }
            }
        }
        self.assertIsNone(self.ctrl.group_students())

    def test_partition_students_empty(self):
            self.db.students = {}
            self.assertIsNone(self.ctrl.partition_students())

    def test_partition_students_nonempty(self):
        self.db.students = {
            '000001': {'id': '000001', 'name': 'Carol', 'average_mark': 60.0},
            '000002': {'id': '000002', 'name': 'Dave',  'average_mark': 40.0}
        }
        self.assertIsNone(self.ctrl.partition_students())

    def test_remove_student_nonexistent(self):
        self.db.students = {}
        __builtins__['input'] = lambda _: '999999'
        self.ctrl.remove_student()
        self.assertEqual(self.db.students, {})

    def test_remove_student_existing(self):
        self.db.students = {'000009': {'id': '000009', 'name': 'Eve', 'email': 'eve@uni.com'}}
        __builtins__['input'] = lambda _: '000009'
        self.ctrl.remove_student()
        self.assertNotIn('000009', self.db.students)

    def test_clear_file_confirm_yes(self):
        self.db.students = {'000010': {'id': '000010'}}
        __builtins__['input'] = lambda _: 'yes'
        self.ctrl.clear_file()
        self.assertEqual(self.db.students, {})

    def test_clear_file_confirm_no(self):
        self.db.students = {'000011': {'id': '000011'}}
        __builtins__['input'] = lambda _: 'no'
        self.ctrl.clear_file()
        self.assertIn('000011', self.db.students)

    def test_clear_file_invalid_then_no(self):
        self.db.students = {'000012': {'id': '000012'}}
        inputs = iter(['maybe', 'no'])
        __builtins__['input'] = lambda _: next(inputs)
        self.ctrl.clear_file()
        self.assertIn('000012', self.db.students)

if __name__ == '__main__':
    unittest.main()
