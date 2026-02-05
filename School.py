# 8) School # (класс School)
# Это “контейнер”, чтобы всё связать. # Задача: общий контейнер. Хранит всех.
# Поля: __students, __teachers, __courses, __groups
# Методы:
# add_student(student) / add_teacher(teacher) / add_course(course) / add_group(group)
# find_student_by_id(student_id) → вернуть Student или None

# models/school.py

class School:
    def __init__(self):
        self.__students = []
        self.__teachers = []
        self.__courses = []
        self.__groups = []
    def add_student(self, student):
        if not student:
            return("Ошибка данных")
        if student in self.__students:
            return("Данный студент уже в списке")
        self.__students.append(student)
    def add_teachers(self, teacher):
        if not teacher:
            return("ошибка данных")
        if teacher in self.__teachers:
            return("Данный преподаватль уже в списке")
        self.__teachers.append(teacher)
    def add_course(self, course):
        if not course:
            return("ошибка данных")
        if course in self.__courses:
            return("Данный курс уже в списке")
        self.__courses.append(course)
    def add_group(self, group):
        if not group:
            return("ошибка данных")
        if group in self.__groups:
            return("Данный курс уже в списке")
        self.__groups.append(group)
        
    def find_student_by_id(self, student_id):
        for student in self.__students:
            student.get_id()
            if student.id == student_id:
                return student
        return None

