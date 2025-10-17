# School Management System

This project is a comprehensive School Management System designed to streamline the management of students, teachers, courses, classes, parents, schedules, events, fees, and disciplinary records. 

## Features

- **Student Management**: Add, update, and manage student information.
- **Teacher Management**: Manage teacher details and their assigned subjects.
- **Course Management**: Define and manage courses offered by the school.
- **Class Management**: Organize classes and assign teachers.
- **Parent Management**: Maintain contact information for parents.
- **Schedule Management**: Create and manage class schedules.
- **Event Management**: Organize school events and activities.
- **Fee Management**: Track and manage student fees.
- **Disciplinary Record Management**: Record and retrieve disciplinary actions.

## Project Structure

```
school-management-system
├── src
│   ├── main.py
│   ├── models
│   │   ├── student.py
│   │   ├── teacher.py
│   │   ├── course.py
│   │   ├── class_.py
│   │   ├── parent.py
│   │   ├── schedule.py
│   │   ├── event.py
│   │   ├── fee.py
│   │   └── disciplinary_record.py
│   ├── data
│   │   ├── students.json
│   │   ├── teachers.json
│   │   ├── courses.json
│   │   ├── classes.json
│   │   ├── parents.json
│   │   ├── schedules.json
│   │   ├── events.json
│   │   ├── fees.json
│   │   ├── disciplinary_records.json
│   │   └── users.json
│   └── utils
│       └── helpers.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd school-management-system
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the application, execute the following command:
```
python src/main.py
```

Follow the on-screen instructions to interact with the school management system.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for details.