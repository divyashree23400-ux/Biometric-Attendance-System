from database.firebase import students_db


class StudentService:

    @staticmethod
    def add_student(student_data):

        roll = student_data["roll"]

        if students_db.child(roll).get():
            return False, "Student already exists."

        students_db.child(roll).set(student_data)

        return True, "Student added successfully."

    @staticmethod
    def update_student(roll, student_data):

        if not students_db.child(roll).get():
            return False, "Student not found."

        students_db.child(roll).update(student_data)

        return True, "Student updated successfully."

    @staticmethod
    def delete_student(roll):

        if not students_db.child(roll).get():
            return False, "Student not found."

        students_db.child(roll).delete()

        return True, "Student deleted successfully."

    @staticmethod
    def get_student(roll):

        return students_db.child(roll).get()

    @staticmethod
    def get_all_students():

        data = students_db.get()

        if data:
            return data

        return {}
    @staticmethod
    def update_student(old_roll, student_data):

     students_db.child(old_roll).update(student_data)

     return True, "Student updated successfully."
    @staticmethod
    def delete_student(roll):

     students_db.child(roll).delete()

     return True, "Student deleted successfully."
    @staticmethod
    def get_student(roll):

     return students_db.child(roll).get() 