from database.firebase import attendance_db


class AttendanceService:

    @staticmethod
    def get_all_attendance():
        return attendance_db.get()

    @staticmethod
    def add_attendance(data):
        attendance_db.push(data)
        return True, "Attendance marked successfully."

    @staticmethod
    def delete_attendance(record_id):
        attendance_db.child(record_id).delete()
        return True, "Attendance deleted successfully."

    @staticmethod
    def get_attendance(record_id):
        return attendance_db.child(record_id).get()