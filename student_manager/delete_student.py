def delete_student(students, student_id):
    """
    Delete a student using their ID.
    Returns True if deleted, otherwise False.
    """
    if student_id in students:
        del students[student_id]
        return True
    return False