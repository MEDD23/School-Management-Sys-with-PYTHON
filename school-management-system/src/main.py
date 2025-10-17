import json
import os
from models.student import Student
from models.teacher import Teacher
from models.course import Course
from models.class_ import Class
from models.parent import Parent
from models.schedule import Schedule
from models.event import Event
from models.fee import Fee
from models.disciplinary_record import DisciplinaryRecord
from models.enrollment import Enrollment
from models.grade import Grade
from models.attendance import Attendance
from utils.menu import main_menu
from utils.authentication import login

class SchoolManagementSystem:
    def __init__(self):
        self.students = []
        self.teachers = []
        self.courses = []
        self.classes = []
        self.parents = []
        self.schedules = []
        self.events = []
        self.fees = []
        self.disciplinary_records = []
        self.enrollments = []
        self.grades = []
        self.attendance = []
        self.users = []
        self.load_data()

    def load_data(self):
        base_dir = os.path.dirname(__file__)
        data_files = {
            os.path.join(base_dir, 'data', 'students.json'): 'students',
            os.path.join(base_dir, 'data', 'teachers.json'): 'teachers',
            os.path.join(base_dir, 'data', 'courses.json'): 'courses',
            os.path.join(base_dir, 'data', 'classes.json'): 'classes',
            os.path.join(base_dir, 'data', 'parents.json'): 'parents',
            os.path.join(base_dir, 'data', 'schedules.json'): 'schedules',
            os.path.join(base_dir, 'data', 'events.json'): 'events',
            os.path.join(base_dir, 'data', 'fees.json'): 'fees',
            os.path.join(base_dir, 'data', 'disciplinary_records.json'): 'disciplinary_records',
            os.path.join(base_dir, 'data', 'enrollments.json'): 'enrollments',
            os.path.join(base_dir, 'data', 'grades.json'): 'grades',
            os.path.join(base_dir, 'data', 'attendance.json'): 'attendance',
            os.path.join(base_dir, 'data', 'users.json'): 'users'
        }

        os.makedirs(os.path.join(base_dir, 'data'), exist_ok=True)

        for filename, attribute in data_files.items():
            if os.path.exists(filename):
                with open(filename, 'r') as f:
                    setattr(self, attribute, json.load(f))
            else:
                with open(filename, 'w') as f:
                    json.dump([], f)

    def save_data(self):
        base_dir = os.path.dirname(__file__)
        data_files = {
            os.path.join(base_dir, 'data', 'students.json'): self.students,
            os.path.join(base_dir, 'data', 'teachers.json'): self.teachers,
            os.path.join(base_dir, 'data', 'courses.json'): self.courses,
            os.path.join(base_dir, 'data', 'classes.json'): self.classes,
            os.path.join(base_dir, 'data', 'parents.json'): self.parents,
            os.path.join(base_dir, 'data', 'schedules.json'): self.schedules,
            os.path.join(base_dir, 'data', 'events.json'): self.events,
            os.path.join(base_dir, 'data', 'fees.json'): self.fees,
            os.path.join(base_dir, 'data', 'disciplinary_records.json'): self.disciplinary_records,
            os.path.join(base_dir, 'data', 'enrollments.json'): self.enrollments,
            os.path.join(base_dir, 'data', 'grades.json'): self.grades,
            os.path.join(base_dir, 'data', 'attendance.json'): self.attendance,
            os.path.join(base_dir, 'data', 'users.json'): self.users
        }

        for filename, data in data_files.items():
            with open(filename, 'w') as f:
                json.dump(data, f, indent=4)

    def manage_students(self):
        print("\n--- Manage Students ---")
        print("1. Add Student")
        print("2. View Students")
        choice = input("Enter your choice: ")
        if choice == "1":
            student_id = input("Student ID: ")
            name = input("Name: ")
            age = input("Age: ")
            student = {"student_id": student_id, "name": name, "age": age}
            self.students.append(student)
            self.save_data()
            print("Student added.")
        elif choice == "2":
            for s in self.students:
                print(s)

    def manage_teachers(self):
        print("\n--- Manage Teachers ---")
        print("1. Add Teacher")
        print("2. View Teachers")
        choice = input("Enter your choice: ")
        if choice == "1":
            teacher_id = input("Teacher ID: ")
            name = input("Name: ")
            subject = input("Subject: ")
            teacher = {"teacher_id": teacher_id, "name": name, "subject": subject}
            self.teachers.append(teacher)
            self.save_data()
            print("Teacher added.")
        elif choice == "2":
            for t in self.teachers:
                print(t)

    def manage_courses(self):
        print("\n--- Manage Courses ---")
        print("1. Add Course")
        print("2. View Courses")
        choice = input("Enter your choice: ")
        if choice == "1":
            course_id = input("Course ID: ")
            name = input("Course Name: ")
            course = {"course_id": course_id, "name": name}
            self.courses.append(course)
            self.save_data()
            print("Course added.")
        elif choice == "2":
            for c in self.courses:
                print(c)

    def manage_classes(self):
        print("\n--- Manage Classes ---")
        print("1. Add Class")
        print("2. View Classes")
        choice = input("Enter your choice: ")
        if choice == "1":
            class_id = input("Class ID: ")
            name = input("Class Name: ")
            class_ = {"class_id": class_id, "name": name}
            self.classes.append(class_)
            self.save_data()
            print("Class added.")
        elif choice == "2":
            for c in self.classes:
                print(c)

    def manage_parents(self):
        print("\n--- Manage Parents ---")
        print("1. Add Parent")
        print("2. View Parents")
        choice = input("Enter your choice: ")
        if choice == "1":
            parent_id = input("Parent ID: ")
            name = input("Parent Name: ")
            parent = {"parent_id": parent_id, "name": name}
            self.parents.append(parent)
            self.save_data()
            print("Parent added.")
        elif choice == "2":
            for p in self.parents:
                print(p)

    def manage_schedules(self):
        print("\n--- Manage Schedules ---")
        print("1. Add Schedule")
        print("2. View Schedules")
        choice = input("Enter your choice: ")
        if choice == "1":
            schedule_id = input("Schedule ID: ")
            details = input("Details: ")
            schedule = {"schedule_id": schedule_id, "details": details}
            self.schedules.append(schedule)
            self.save_data()
            print("Schedule added.")
        elif choice == "2":
            for s in self.schedules:
                print(s)

    def manage_events(self):
        print("\n--- Manage Events ---")
        print("1. Add Event")
        print("2. View Events")
        choice = input("Enter your choice: ")
        if choice == "1":
            event_id = input("Event ID: ")
            name = input("Event Name: ")
            event = {"event_id": event_id, "name": name}
            self.events.append(event)
            self.save_data()
            print("Event added.")
        elif choice == "2":
            for e in self.events:
                print(e)

    def manage_fees(self):
        print("\n--- Manage Fees ---")
        print("1. Add Fee")
        print("2. View Fees")
        choice = input("Enter your choice: ")
        if choice == "1":
            fee_id = input("Fee ID: ")
            amount = input("Amount: ")
            fee = {"fee_id": fee_id, "amount": amount}
            self.fees.append(fee)
            self.save_data()
            print("Fee added.")
        elif choice == "2":
            for f in self.fees:
                print(f)

    def manage_disciplinary_records(self):
        print("\n--- Manage Disciplinary Records ---")
        print("1. Add Record")
        print("2. View Records")
        choice = input("Enter your choice: ")
        if choice == "1":
            record_id = input("Record ID: ")
            description = input("Description: ")
            record = {"record_id": record_id, "description": description}
            self.disciplinary_records.append(record)
            self.save_data()
            print("Record added.")
        elif choice == "2":
            for r in self.disciplinary_records:
                print(r)

    def manage_enrollments(self):
        print("\n--- Manage Enrollments ---")
        print("1. Add Enrollment")
        print("2. View Enrollments")
        choice = input("Enter your choice: ")
        if choice == "1":
            student_id = input("Student ID: ")
            class_id = input("Class ID: ")
            enrollment_date = input("Enrollment Date (YYYY-MM-DD): ")
            # Use a dictionary instead of Enrollment class for simplicity
            enrollment = {
                "student_id": student_id,
                "class_id": class_id,
                "enrollment_date": enrollment_date
            }
            self.enrollments.append(enrollment)
            self.save_data()
            print("Enrollment added.")
        elif choice == "2":
            for e in self.enrollments:
                print(e)

    def manage_grades(self):
        print("\n--- Manage Grades ---")
        print("1. Add Grade")
        print("2. View Grades")
        choice = input("Enter your choice: ")
        if choice == "1":
            student_id = input("Student ID: ")
            course_id = input("Course ID: ")
            grade_value = input("Grade: ")
            grade = {
                "student_id": student_id,
                "course_id": course_id,
                "grade": grade_value
            }
            self.grades.append(grade)
            self.save_data()
            print("Grade added.")
        elif choice == "2":
            for g in self.grades:
                print(g)

    def manage_attendance(self):
        print("\n--- Manage Attendance ---")
        print("1. Add Attendance")
        print("2. View Attendance")
        choice = input("Enter your choice: ")
        if choice == "1":
            student_id = input("Student ID: ")
            date = input("Date (YYYY-MM-DD): ")
            status = input("Status (Present/Absent/Late): ")
            attendance = {
                "student_id": student_id,
                "date": date,
                "status": status
            }
            self.attendance.append(attendance)
            self.save_data()
            print("Attendance added.")
        elif choice == "2":
            for a in self.attendance:
                print(a)

    def run(self):
        print("Welcome to the School Management System")
        if not login(self.users):
            return
        while True:
            choice = main_menu()
            if choice == "1":
                self.manage_students()
            elif choice == "2":
                self.manage_teachers()
            elif choice == "3":
                self.manage_courses()
            elif choice == "4":
                self.manage_classes()
            elif choice == "5":
                self.manage_enrollments()
            elif choice == "6":
                self.manage_grades()
            elif choice == "7":
                self.manage_attendance()
            elif choice == "8":
                self.manage_parents()
            elif choice == "9":
                self.manage_schedules()
            elif choice == "10":
                self.manage_events()
            elif choice == "11":
                self.manage_fees()
            elif choice == "12":
                self.manage_disciplinary_records()
            elif choice == "13":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    sms = SchoolManagementSystem()
    sms.run()