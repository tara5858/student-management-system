

from student_manager.delete_student import delete_student


def test_delete_existing_student():
    students = {1: "Ali", 2: "Sara"}

    assert delete_student(students, 1) is True
    assert students == {2: "Sara"}


def test_delete_missing_student():
    students = {1: "Ali"}

    assert delete_student(students, 99) is False
    assert students == {1: "Ali"}