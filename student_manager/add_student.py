def add_student(students, student_id, name, age):
    if student_id in students:
        return False

    students[student_id] = {
        "name": name,
        "age": age
    }

    return True