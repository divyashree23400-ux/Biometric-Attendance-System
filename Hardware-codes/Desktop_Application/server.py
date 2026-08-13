from flask import Flask, jsonify
from flask_cors import CORS
import sys
import os

# Ensure Python can find your teammate's database folder
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the secure Firebase connection your teammate already wrote
from database.firebase import students_db, attendance_db

app = Flask(__name__)
CORS(app) # This allows your local index.html to request data securely

@app.route('/api/students', methods=['GET'])
def get_students():
    """Securely fetches students and sends them to the website."""
    try:
        data = students_db.get() or {}
        # Convert Firebase data into a simple list for the website
        students_list = list(data.values()) if isinstance(data, dict) else data
        return jsonify(students_list)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/attendance', methods=['GET'])
def get_attendance():
    """Securely fetches attendance logs and sends them to the website."""
    try:
        data = attendance_db.get() or {}
        attendance_list = list(data.values()) if isinstance(data, dict) else data
        return jsonify(attendance_list)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("=============================================")
    print("🛡️ Secure Backend API Running!")
    print("📡 Website can now request data at http://localhost:5000")
    print("=============================================")
    app.run(port=5000, debug=True)