class Storage:
    def __init__(self,data):
        self.__data = {
            "students" : [],
            "teacher" : [],
            "courses" : []
        }
    
    def save_students(self, list):
        self.__data["students"].append(list)

    def save_teacher(self,list):
        self.__data["teacher"].append(list)

    def save_courses(self,list):
        self.__data["courses"].append(list)
    
    def load(self):
        for key , value in self.__data.items():
            print(f"{key}: {value}")
