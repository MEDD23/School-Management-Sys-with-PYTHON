class DisciplinaryRecord:
    def __init__(self, student_id, action, date, description):
        self.student_id = student_id
        self.action = action
        self.date = date
        self.description = description

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "action": self.action,
            "date": self.date.isoformat(),
            "description": self.description
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            student_id=data["student_id"],
            action=data["action"],
            date=datetime.fromisoformat(data["date"]),
            description=data["description"]
        )