import unittest
from controller.subject_controller import SubjectController
from model.subject import Subject
from utils import MAX_SUBJECTS

class test_subject_DB:
    def __init__(self, students=None):
        self.students = students or {}

    def load(self):
        return self.students

    def save(self, students):
        self.students = students

class TestSubjectController(unittest.TestCase):
    def setUp(self):
        self.student_id = '000001'
        self.db = test_subject_DB( {
            self.student_id: {
                'id': self.student_id,
                'enrolement_list': {},
                'average_mark': 0.0
            }
        })
        self.ctrl = SubjectController(self.db)

    def tearDown(self):
        if 'input' in __builtins__:
            del __builtins__['input']

    def test_get_enrolements_existing(self):
        result = self.ctrl.get_enrolements(self.student_id)
        self.assertIsInstance(result, dict)

    def test_get_enrolements_nonexistent(self):
        result = self.ctrl.get_enrolements('999')
        self.assertEqual(result, {})

    def test_calculate_average_mark_empty(self):
        self.ctrl.calculate_average_mark(self.student_id)
        self.assertEqual(self.db.students[self.student_id]['average_mark'], 0.0)

    def test_calculate_average_mark_nonempty(self):
        self.db.students[self.student_id]['enrolement_list'] = {
            '101': {'mark': 80}, '102': {'mark': 60}
        }
        self.ctrl.calculate_average_mark(self.student_id)
        self.assertEqual(self.db.students[self.student_id]['average_mark'], 70.0)

    def test_enrol_within_limit(self):
        sub = Subject()
        sub.id = '101'; sub.mark = 80; sub.grade = 'D'
        import controller.subject_controller as sc_mod
        original_Sub = sc_mod.Subject
        sc_mod.Subject = lambda: sub
        __builtins__['input'] = lambda _: ''
        try:
            self.ctrl.enrol(self.student_id)
            enrols = self.db.students[self.student_id]['enrolement_list']
            self.assertIn('101', enrols)
            self.assertEqual(self.db.students[self.student_id]['average_mark'], 80.0)
        finally:
            sc_mod.Subject = original_Sub

    def test_enrol_exceeds_limit(self):
        self.db.students[self.student_id]['enrolement_list'] = {
            str(i): {'id': str(i), 'mark': 50, 'grade': 'P'} for i in range(MAX_SUBJECTS)
        }
        self.ctrl.enrol(self.student_id)
        self.assertEqual(len(self.db.students[self.student_id]['enrolement_list']), MAX_SUBJECTS)

    def test_remove_subject_existing_and_nonexistent(self):
        self.db.students[self.student_id]['enrolement_list'] = {
            '201': {'id': '201', 'mark': 70, 'grade': 'C'}
        }
        __builtins__['input'] = lambda _: '201'
        self.ctrl.remove_subject(self.student_id)
        self.assertNotIn('201', self.db.students[self.student_id]['enrolement_list'])

        __builtins__['input'] = lambda _: '999'
        self.ctrl.remove_subject(self.student_id)
        self.assertEqual(self.db.students[self.student_id]['enrolement_list'], {})

    def test_show_subjects(self):
        self.ctrl.show_subjects(self.student_id)
        self.db.students[self.student_id]['enrolement_list'] = {
            '0000001': {'id': '0000001', 'mark': 90, 'grade': 'HD'}
        }
        self.ctrl.show_subjects(self.student_id)

    def test_change_password(self):
        self.db.students['000002'] = {'id': '000002', 'password': 'Oldpass123'}
        self.ctrl = SubjectController(self.db)
        inputs = iter([
            'badpass',       
            'Goodjob12345', 
            'notmatch', 
            'Goodj12345',
            'Goodjob12345'  
        ])
        __builtins__['input'] = lambda _: next(inputs)
        self.ctrl.change_password('000002')
        self.assertEqual(self.db.students['000002']['password'], 'Goodjob12345')

if __name__ == '__main__':
    unittest.main()
