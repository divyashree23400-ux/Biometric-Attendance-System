import sys
import os

# Connect to your teammate's Firebase setup just like the bridge does
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from database.firebase import students_db

print("🔍 Scanning Firebase for students...\n")

# Fetch everyone from the database
all_students = students_db.get()

if not all_students:
    print("Database is already empty!")
    sys.exit()

# Loop through and ask if you want to delete them
for key, data in all_students.items():
    name = data.get('name', 'Unknown')
    sid = data.get('id', 'No ID')
    
    # Automatically protect SAII
    if name == "SAII":
        print(f"🛡️  Keeping Active Student: {name} (ID: {sid})")
        continue

    # Ask for permission to delete
    choice = input(f"🗑️  Permanently delete '{name}' (ID: {sid})? (y/n): ")
    
    if choice.lower() == 'y':
        students_db.child(key).delete()
        print(f"   ✅ Hard Deleted {name}!")
    else:
        print(f"   ⏭️ Skipped {name}")

print("\n✨ Database Cleanup Complete! Refresh your website dashboard.")