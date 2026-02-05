# 4) Course
# Инкапсуляция: __title, __teacher, __students
# set_teacher(teacher), add_student(student), remove_student(student), list_students()

# 4) Course
# Поля: __title, __teacher, __students
# Методы:
# set_teacher(teacher) (если не Teacher — ошибка
# add_student(student) (без дублей)
# remove_student(student)
# list_students() (возвращает копию)

class Course():
    def __init__(self,title, teacher, students):
        self.__title=title
        self.__teacher=teacher
        self.__students=[]

    def set_teacher(self,teacher):
        if not teacher.strip():
            print("Введите корректное имя преподавателя")
            return
        self.__teacher = teacher
        
    def add_student(self,student):
          self.__students.append(student)


    def remove_student(student):
        if student not in self.__students:
            print("Такого студента нет на курсе")
            return
        self.__students.remove(student)
    
    def list_students(self):
        print(self.__students)



    



        


        