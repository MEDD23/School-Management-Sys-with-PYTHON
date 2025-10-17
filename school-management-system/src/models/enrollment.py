class Enrollment:
    def __init__(self, student_id, class_id, enrollment_date):
        self.student_id = student_id
        self.class_id = class_id
        self.enrollment_date = enrollment_date

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "class_id": self.class_id,
            "enrollment_date": self.enrollment_date
        }