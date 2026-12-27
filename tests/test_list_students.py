
from student_manager.list_students import list_students


def test_list_students():
    students = {
        1: {"name": "Ali", "age": 22},
        2: {"name": "Sara", "age": 21}
    }

    assert len(list_students(students)) == 2


def test_list_empty_students():
    students = {}

    assert list_students(students) == []
    result = list_students(students)

    assert len(result) == 2


def test_empty_student_list():
    students = {}

    result = list_students(students)

    assert result == []
