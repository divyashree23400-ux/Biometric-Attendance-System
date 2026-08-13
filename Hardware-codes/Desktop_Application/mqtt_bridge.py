import paho.mqtt.client as mqtt
import json
import ssl
import sys
import os

# Connect to your teammate's Firebase setup
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from database.firebase import students_db, attendance_db

# MQTT Credentials (HiveMQ)
MQTT_BROKER = "2ddafabea5954167af1f8db5c2df1d07.s1.eu.hivemq.cloud"
MQTT_PORT = 8883
MQTT_USER = "titussol"
MQTT_PASS = "titussol2026"

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("🚀 MQTT Bridge Connected to HiveMQ Broker!")
        print("Listening for incoming ESP32 scans...")
        # Subscribe to the specific ESP32 broadcast topics
        client.subscribe("titus/attendance/scan")
        client.subscribe("titus/attendance/students/add")
        client.subscribe("titus/attendance/students/delete") 
        client.subscribe("titus/attendance/students/update") 
    else:
        print(f"Failed to connect, return code {rc}")

def on_message(client, userdata, msg):
    try:
        topic = msg.topic
        # Decode the JSON payload sent by the ESP32
        payload = json.loads(msg.payload.decode("utf-8"))
        
        if topic == "titus/attendance/scan":
            print(f"📥 New Scan Caught: {payload.get('name')} via {payload.get('method')}")
            # Push directly to the Firebase 'attendance' node using Master Access
            attendance_db.push(payload)
            print("✅ Saved to Firebase!")

        elif topic == "titus/attendance/students/add":
            print(f"📥 New Student Enrolled: {payload.get('name')}")
            payload["hardware_synced"] = "Yes" # <-- Force status to Yes
            # Push directly to the Firebase 'students' node
            students_db.push(payload)
            print("✅ Saved to Firebase!")

        elif topic == "titus/attendance/students/delete":
            student_id = payload.get("id")
            print(f"🗑️ Soft Deleting Student ID: {student_id}")
            # Search Firebase for the ID and soft delete it
            docs = students_db.order_by_child("id").equal_to(student_id).get()
            if docs:
                for key in docs:
                    # <-- SOFT DELETE: Update status instead of deleting the row -->
                    students_db.child(key).update({"hardware_synced": "Removed"})
                print("✅ Marked as Removed in Firebase!")

        elif topic == "titus/attendance/students/update":
            student_id = payload.get("id")
            print(f"🔄 Updating Student ID: {student_id}")
            payload["hardware_synced"] = "Yes" # <-- Re-activate if they were removed
            # Search Firebase for the ID and update it
            docs = students_db.order_by_child("id").equal_to(student_id).get()
            if docs:
                for key in docs:
                    students_db.child(key).update(payload)
                print("✅ Updated in Firebase!")

    except Exception as e:
        print(f"Error processing message: {e}")

# Setup MQTT Client using standard TLS security
client = mqtt.Client(client_id="titus-python-backend-bridge")
client.username_pw_set(MQTT_USER, MQTT_PASS)
client.tls_set(tls_version=ssl.PROTOCOL_TLS) 

# Assign the connection and message tracking events
client.on_connect = on_connect
client.on_message = on_message

print("⏳ Connecting to HiveMQ...")
client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)

# Keep the script running forever to listen for scans
client.loop_forever()