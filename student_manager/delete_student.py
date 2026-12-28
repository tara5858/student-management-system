
def delete_student(students, student_id):

    if student_id not in students:
        return False

    del students[student_id]

    return True

