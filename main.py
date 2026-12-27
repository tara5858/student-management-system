
import json
import os

from student_manager.add_student import add_student
from student_manager.delete_student import delete_student
from student_manager.search_student import search_student
from student_manager.list_students import list_students


DATA_FILE = "students.json"


# Load students from JSON file
def load_students():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            return {int(student_id): student
                    for student_id, student in data.items()}

        except (json.JSONDecodeError, ValueError):
            print("Warning: Could not read student data.")
            return {}

    return {}


# Save students to JSON file
def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4, ensure_ascii=False)


# Add a new student
def add_student_menu(students):
    print("\n--- Add Student ---")

    try:
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ").strip()
        age = int(input("Enter Student Age: "))

        if not name:
            print("Name cannot be empty.")
            return

        if age <= 0:
            print("Age must be greater than zero.")
            return

        result = add_student(students, student_id, name, age)

        if result:
            save_students(students)
            print("Student added successfully!")
        else:
            print("Error: Student ID already exists.")

    except ValueError:
        print("Please enter valid numeric values for ID and age.")


# Search for a student
def search_student_menu(students):
    print("\n--- Search Student ---")

    try:
        student_id = int(input("Enter Student ID: "))
        student = search_student(students, student_id)

        if student:
            print("\nStudent Found!")
            print("----------------------")
            print("ID:", student_id)
            print("Name:", student["name"])
            print("Age:", student["age"])
        else:
            print("Student not found.")

    except ValueError:
        print("Please enter a valid Student ID.")


# List all students
def list_students_menu(students):
    print("\n--- All Students ---")

    students_list = list_students(students)

    if not students_list:
        print("No students available.")
        return

    for index, student in enumerate(students_list, start=1):
        print("----------------------")
        print(f"Student #{index}")
        print("Name:", student["name"])
        print("Age:", student["age"])


# Delete a student
def delete_student_menu(students):
    print("\n--- Delete Student ---")

    try:
        student_id = int(input("Enter Student ID: "))

        result = delete_student(students, student_id)

        if result:
            save_students(students)
            print("Student deleted successfully!")
        else:
            print("Student not found.")

    except ValueError:
        print("Please enter a valid Student ID.")


# Main program
def main():
    students = load_students()

    while True:
        print("\n")
        print("=" * 40)
        print("       STUDENT MANAGEMENT SYSTEM")
        print("=" * 40)
        print("1. Add Student")
        print("2. Search Student")
        print("3. List All Students")
        print("4. Delete Student")
        print("5. Exit")
        print("=" * 40)

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student_menu(students)

        elif choice == "2":
            search_student_menu(students)

        elif choice == "3":
            list_students_menu(students)

        elif choice == "4":
            delete_student_menu(students)

        elif choice == "5":
            print("\nThank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    main()
