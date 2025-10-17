class Schedule:
    def __init__(self):
        self.schedule = {}

    def add_class(self, class_name, time_slot):
        if time_slot not in self.schedule:
            self.schedule[time_slot] = []
        self.schedule[time_slot].append(class_name)

    def remove_class(self, class_name, time_slot):
        if time_slot in self.schedule and class_name in self.schedule[time_slot]:
            self.schedule[time_slot].remove(class_name)

    def get_schedule(self):
        return self.schedule

    def clear_schedule(self):
        self.schedule.clear()