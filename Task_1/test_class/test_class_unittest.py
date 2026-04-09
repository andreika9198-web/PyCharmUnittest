import unittest

from Task_1.Class.my_class import Teacher,DisciplineTeacher
#Тестируем класс Teacher
class TestTeacher(unittest.TestCase):
    def setUp(self):
        self.teacher_obj = Teacher('test_name', 'test_education','test_experience')

    # Тест: свойство name должно возвращать имя учителя
    def test_01_name(self):
        self.assertEqual(self.teacher_obj.name, 'test_name')

    # Тест: свойство experience должно возвращать опыт работы
    def test_02_education(self):
        self.assertEqual(self.teacher_obj.education, 'test_education')

     #Тест: свойство experience должно возвращать опыт работы
    def test_03_experience(self):
        self.assertEqual(self.teacher_obj.experience, 'test_experience')

    # Тестируем установку опыта работы:
    def test_04_experience_setter(self):
        # 1. Корректное значение (строка с числом 0-70) - обновляется
         self.teacher_obj.experience = '55'
         self.assertEqual(self.teacher_obj.experience, '55')
        # 2. Значение вне диапазона - не обновляется
         self.teacher_obj.experience = '90'
        # 3. Некорректный тип данных - вызывает ValueError
         self.assertEqual(self.teacher_obj.experience, '55')
         with self.assertRaises(ValueError):
             self.teacher_obj.experience = "Пять"

    # Тест: возвращает строку с данными учителя
    def test_05_get_teacher_data(self):
        expected = 'test_name, образование test_education, опыт работы test_experience года'
        self.assertEqual(self.teacher_obj.get_teacher_data(),expected)

    # Тест: возвращает строку о выставлении оценки студенту
    def test_06_add_mark(self):
        expected = 'test_name поставил оценку 5 студенту Виктор'
        self.assertEqual(self.teacher_obj.add_mark('Виктор', '5'), expected)

    # Тест: возвращает строку об удалении оценки студента
    def test_07_remove_mark(self):
        expected = 'test_name удалил оценку 5 студенту Виктор'
        self.assertEqual(self.teacher_obj.remove_mark('Виктор', '5'), expected)

    # Тест: возвращает строку о проведении консультации
    def test_08_give_a_consultation(self):
        expected = 'test_name провел консультацию в классе 8a'
        self.assertEqual(self.teacher_obj.give_a_consultation('8a'), expected)

    # #Тестируем класс DisciplineTeacher
class TestDisciplineTeacher(unittest.TestCase):
    def setUp(self):
        self.discipline_teacher_obj = DisciplineTeacher('test_name',
                         'test_education',
                         'test_experience',
                         'test_discipline',
                         'test_job_title')

    # Тест: свойство discipline должно возвращать предмет
    def test_09_discipline(self):
        self.assertEqual(self.discipline_teacher_obj.discipline, 'test_discipline')

    # Тест: свойство job_title должно возвращать должность
    def test_10_job_title(self):
        self.assertEqual(self.discipline_teacher_obj.job_title, 'test_job_title')

    # Тест: сеттер job_title - проверка установки должности
    def test_11_job_title_setter(self):
        self.discipline_teacher_obj.job_title = 'Завуч'
        self.assertEqual(self.discipline_teacher_obj.job_title, 'Завуч')
        self.discipline_teacher_obj.job_title = 'Программист'
        self.assertEqual(self.discipline_teacher_obj.job_title, 'Завуч')

    # Тест: возвращает строку с данными учителя, предмет и должность
    def test_12_get_teacher_data(self):
        expected = """test_name, образование test_education, опыт работы test_experience года
Предмет test_discipline должность test_job_title"""
        self.assertEqual(self.discipline_teacher_obj.get_teacher_data(), expected)

    # Тест: возвращает строку о выставлении оценки студенту, предмет
    def test_13_add_mark(self):
        expected = """test_name поставил оценку 5 студенту Виктор
Предмет: test_discipline"""
        self.assertEqual(self.discipline_teacher_obj.add_mark('Виктор', '5'), expected)

    # Тест: возвращает строку об удалении оценки студента, предмет
    def test_14_remove_mark(self):
        expected = """test_name удалил оценку 5 студенту Виктор
Предмет: test_discipline"""
        self.assertEqual(self.discipline_teacher_obj.remove_mark('Виктор', '5'), expected)

    # Тест: возвращает строку о проведении консультации, предмет
    def test_15_give_a_consultation(self):
        expected = """test_name провел консультацию в классе 8a
По предмету test_discipline как test_job_title"""
        self.assertEqual(self.discipline_teacher_obj.give_a_consultation('8a'), expected)