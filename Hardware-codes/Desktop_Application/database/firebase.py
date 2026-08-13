import firebase_admin
from firebase_admin import credentials
from firebase_admin import db

import os
from firebase_admin import credentials

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

KEY_PATH = os.path.join(BASE_DIR, "serviceAccountKey.json")

print(KEY_PATH)

cred = credentials.Certificate(KEY_PATH)

firebase_admin.initialize_app(cred, {
    "databaseURL": "https://biometric-attendance-project-default-rtdb.firebaseio.com/"
})

students_db = db.reference("students")
attendance_db = db.reference("attendance")
reports_db = db.reference("reports")
settings_db = db.reference("settings")