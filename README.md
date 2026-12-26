# Student Management System

## 1. Project Description
Student Management System is a simple Python application designed to manage student information.

The system allows users to add, delete, search, and display students.

This project was developed as part of a DevOps assignment to practice Git, GitHub, Unit Testing, and Continuous Integration (CI).

## 2. Team Members

| Name | Responsibilities |
|---|---|
| Maruoa bennai | Delete Student Feature |
| Nadjla abouda | Add Student Feature |
| Khedidja Hemmal | Search and List Students Features |
| [Your Name] | Delete Student Feature |
| [Member 2 Name] | Add Student Feature |
| [Member 3 Name] | Search and List Students Features |

## 3. Project Features

- Add a new student.
- Delete an existing student.
- Search for a student by ID.
- Display the list of all students.
- Prevent adding students with duplicate IDs.

## 4. Project Structure

```text
student-management-system/
│
├── student_manager/
│   ├── __init__.py
│   ├── add_student.py
│   ├── delete_student.py
│   ├── search_student.py
│   └── list_students.py
│
├── tests/
│   ├── test_add_student.py
│   ├── test_delete_student.py
│   ├── test_search_student.py
│   └── test_list_students.py
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 5. Technologies Used

- Python 3.12
- Git
- GitHub
- Pytest
- Ruff
- GitHub Actions

## 6. Installation

Clone the repository:

```bash
git clone https://github.com/USERNAME/student-management-system.git
```

Go to the project directory:

```bash
cd student-management-system
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 7. Running the Project

The project contains Python modules for managing student records.

The main operations are:

- `add_student()`
- `delete_student()`
- `search_student()`
- `list_students()`

## 8. Running Unit Tests

Run all unit tests using:

```bash
pytest -v
```

The tests verify that each feature works correctly, including successful operations and invalid or missing student IDs.

## 9. Code Quality

Run Ruff to check code quality:

```bash
ruff check .
```

## 10. Continuous Integration (CI)

This project uses GitHub Actions to automate quality checks and unit tests.

The CI pipeline is triggered when:

- Code is pushed to the `main` branch.
- A Pull Request is created targeting the `main` branch.

The pipeline performs the following steps:

1. Checkout the repository.
2. Set up Python.
3. Install project dependencies.
4. Run Ruff code-quality checks.
5. Execute unit tests using Pytest.

## 11. Continuous Deployment (CD)

CD is not implemented in the current version of this project.

## 12. Git Workflow

Each team member works on a separate feature branch.

The development process follows these steps:

1. Create a feature branch.
2. Implement a feature.
3. Write unit tests.
4. Push the branch to GitHub.
5. Create a Pull Request.
6. Ask another team member to review the code.
7. Merge the Pull Request into `main`.

Feature branches are kept in the repository for evaluation.

## 13. Project Objective

The objective of this project is to apply DevOps practices through collaborative development, version control, automated testing, code quality checks, and Continuous Integration.
