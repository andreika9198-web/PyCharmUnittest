import unittest

from Task_1.Class.my_class import Teacher,DisciplineTeacher

class TestTeacher(unittest.TestCase):
    def setUp(self):
        #self.teacher_cls = Teacher
        self.teacher_obj = Teacher('test_name', 'test_education','test_experience')

    def test_01_name(self):
        self.assertEqual(self.teacher_obj.name, 'test_name')

    def test_02_education(self):
        self.assertEqual(self.teacher_obj.education, 'test_education')

    def test_03_experience(self):
        self.assertEqual(self.teacher_obj.experience, 'test_experience')

    def test_04_experience_setter(self):
         self.teacher_obj.experience = '55'
         self.assertEqual(self.teacher_obj.experience, '55')
         self.teacher_obj.experience = '90'
         self.assertEqual(self.teacher_obj.experience, '55')
         with self.assertRaises(ValueError):
             self.teacher_obj.experience = "Пять"