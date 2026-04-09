#Класс для задания 1
class Teacher:
    def __init__(self,name,education,experience):
        self._name = name
        self._education = education
        self._experience = experience

    @property
    def name(self):
        """Возвращает имя учителя"""
        return self._name

    @property
    def education(self):
        """Возвращает образование учителя"""
        return self._education

    @property
    def experience(self):
        """Возвращает стаж работы"""
        return self._experience

    @experience.setter
    def experience(self,new_experience):
        if isinstance(new_experience, str) and new_experience.isdigit():
            if 0 <= int(new_experience) <= 70:
                self._experience = new_experience
                print('Опыт работы , был успешно обновлен')
            else:
                print('Данные по опыту работа , находятся в не диапазоне 0 - 70')
        else:
            raise ValueError('Год может быть только целым значением.')


    def get_teacher_data(self):
        return  f'{self._name}, образование {self._education}, опыт работы {self._experience} года'

    def add_mark(self,name_student,grade):
        return f'{self._name} поставил оценку {grade} студенту {name_student}'

    def remove_mark(self,name_student,grade):
        return f'{self._name} удалил оценку {grade} студенту {name_student}'

    def give_a_consultation(self,number_class):
        return f'{self._name} провел консультацию в классе {number_class}'

#Класс для задания 2
class DisciplineTeacher(Teacher):
    def __init__(self,name,education,experience,discipline,job_title):
        super().__init__(name,education,experience)
        self._discipline = discipline
        self._job_title =  job_title

    @property
    def discipline(self):
        """Возвращает названия предмета"""
        return  self._discipline

    @property
    def job_title(self):
        """Возвращает название должности"""
        return  self._job_title

    @job_title.setter
    def job_title(self,new_job_title):
        if new_job_title.strip().lower() in ['завуч', 'директор', 'учитель старших классов','учитель']:
            self._job_title = new_job_title.strip().capitalize()
            print('Данные успешно изменены')
        else:
            print('Такой должности нету')

    def get_teacher_data(self):
        base = super().get_teacher_data()
        return f'{base}\nПредмет {self._discipline} должность {self._job_title}'

    def add_mark(self,name_student,grade):
        base = super().add_mark(name_student,grade)
        return f'{base}\nПредмет: {self._discipline}'

    def remove_mark(self, name_student,grade):
        base =  super().remove_mark(name_student,grade)
        return f'{base}\nПредмет: {self._discipline}'

    def give_a_consultation(self,number_class):
        base = super().give_a_consultation(number_class)
        return  f'{base}\nПо предмету {self._discipline} как {self._job_title}'


if __name__ == '__main__':
    my_class = DisciplineTeacher('Иван Петров','БГПУ','4','Химия','Директор')
    my_class.job_title = ' Завуч'
    print(my_class.get_teacher_data())
    print(my_class.add_mark("Петр Сидоров","4"))
