class Course:
    def __init__(self, name, code):
        self.name = name
        self.code = code

    def get_course_details(self):
        return {
            "name": self.name,
            "code": self.code
        }

    def update_course_name(self, new_name):
        self.name = new_name

    def update_course_code(self, new_code):
        self.code = new_code