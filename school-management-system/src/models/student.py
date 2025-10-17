class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def update_grade(self, new_grade):
        self.grade = new_grade

    def get_info(self):
        return {
            "name": self.name,
            "age": self.age,
            "grade": self.grade
        }