
from student_manager.delete_student import delete_student


def test_delete_existing_student():
    students = {
        1: {"name": "Ali", "age": 22},
        2: {"name": "Sara", "age": 21}
    }

    result = delete_student(students, 1)

    assert result is True
    assert 1 not in students
    assert len(students) == 1


def test_delete_non_existing_student():
    students = {
        1: {"name": "Ali", "age": 22}
    }

    result = delete_student(students, 5)

    assert result is False
    assert len(students) == 1
def test_delete_student():
    students = {1: {"name": "Ali", "age": 22}}

    result = delete_student(students, 1)

    assert result == True
    assert 1 not in students


def test_delete_nonexistent_student():
    students = {}

    result = delete_student(students, 5)

    assert result == False
