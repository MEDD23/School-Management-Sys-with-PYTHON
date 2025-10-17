class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    def get_info(self):
        return {
            "name": self.name,
            "subject": self.subject
        }

    def assign_homework(self, homework):
        # Logic to assign homework
        pass

    def grade_homework(self, homework_id, grade):
        # Logic to grade homework
        pass

    def communicate_with_parents(self, message):
        # Logic to communicate with parents
        pass