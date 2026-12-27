
from student_manager.search_student import search_student


def test_search_existing_student():
    students = {
        1: {"name": "Ali", "age": 22}
    }

    assert search_student(students, 1) == {
        "name": "Ali", "age": 22
    }


def test_search_non_existing_student():
    students = {}

    assert search_student(students, 5) is None
    students = {1: {"name": "Ali", "age": 22}}

    result = search_student(students, 1)

    assert result["name"] == "Ali"


def test_search_nonexistent_student():
    students = {}

    result = search_student(students, 5)

    assert result is None
