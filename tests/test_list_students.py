
from student_manager.list_students import list_students


def test_list_students():
    students = {
        1: {"name": "Ali", "age": 22},
        2: {"name": "Sara", "age": 21}
    }

    result = list_students(students)

    assert len(result) == 2
    assert result[0]["name"] == "Ali"
    assert result[1]["name"] == "Sara"


def test_list_empty_students():
    students = {}

    result = list_students(students)

    assert result == []
    assert len(result) == 0
