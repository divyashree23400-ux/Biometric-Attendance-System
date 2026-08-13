class ReportService:

    @staticmethod
    def generate_report(from_date, to_date, roll, report_type):
        return [
            {
                "roll": "101",
                "name": "Krishna",
                "date": "15-05-2026",
                "time": "09:00 AM",
                "status": "Present"
            },
            {
                "roll": "102",
                "name": "Rahul Sharma",
                "date": "15-05-2026",
                "time": "09:03 AM",
                "status": "Present"
            },
            {
                "roll": "103",
                "name": "Anjali Patel",
                "date": "15-05-2026",
                "time": "09:05 AM",
                "status": "Late"
            }
        ]

    @staticmethod
    def export_csv(data):
        return True