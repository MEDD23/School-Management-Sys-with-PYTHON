class Event:
    def __init__(self, title, date, location, description):
        self.title = title
        self.date = date
        self.location = location
        self.description = description

    def __str__(self):
        return f"Event(title={self.title}, date={self.date}, location={self.location}, description={self.description})"

    def to_dict(self):
        return {
            "title": self.title,
            "date": self.date,
            "location": self.location,
            "description": self.description
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data.get("title"),
            date=data.get("date"),
            location=data.get("location"),
            description=data.get("description")
        )