class Class:
    def __init__(self, class_name, teacher):
        self.class_name = class_name
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, student):
        self.students.remove(student)

    def get_student_list(self):
        return self.students

    def __str__(self):
        return f"Class: {self.class_name}, Teacher: {self.teacher}, Students: {len(self.students)}"