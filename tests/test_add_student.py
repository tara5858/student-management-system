from student_manager.add_student import add_student


def test_add_student():
    students = {}
    result = add_student(students, 1, "Ali", 22)

    assert result == True
    assert students[1]["name"] == "Ali"


def test_add_duplicate_student():
    students = {1: {"name": "Ali", "age": 22}}

    result = add_student(students, 1, "Sara", 21)

    assert result == False


    