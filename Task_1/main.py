from Class.my_class import Teacher,DisciplineTeacher
if __name__ == '__main__':
    #Задание 1
    my_class_1 = Teacher('Иван Петров','БГПУ','4')

    print(my_class_1.name)
    print(my_class_1.education)
    print(my_class_1.experience)
    print('')

    # 4 метода
    print(my_class_1.get_teacher_data())
    print(my_class_1.add_mark("Петр Сидоров","4"))
    print(my_class_1.remove_mark('Дмитрий Степанов','3'))
    print(my_class_1.give_a_consultation('9Б'))

    print('')
    my_class_1.experience = '10'
    print(my_class_1.experience)
    print('_________________________________________________________________')

    # Задание 2
    my_class_2 = DisciplineTeacher('Иван Петров','БГПУ','4','Химия','Директор')
    print(my_class_2.discipline)
    print(my_class_2.job_title)
    print('')

    #4 метода
    print(my_class_2.get_teacher_data())
    print('')

    print(my_class_2.add_mark("Петр Сидоров", "4"))
    print('')

    print(my_class_2.remove_mark('Дмитрий Степанов', '3'))
    print('')

    print(my_class_2.give_a_consultation('9Б'))
    print('')

    #Проверяем изменение данных на завуч
    my_class_2.job_title = ' Завуч'
    print(my_class_2.get_teacher_data())
    print('')
    print(my_class_2.give_a_consultation('9Б'))
    print('')

    #Если изменяемой должности нет в списке, выдаст ошибку.
    #Список должностей['завуч', 'директор', 'учитель старших классов','учитель']
    my_class_2.job_title = ' Слесарь'
