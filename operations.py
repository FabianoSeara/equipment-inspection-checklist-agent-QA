import database
from datetime import datetime
import hashlib


def generate_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()


def register_inspector(name, registration_id):
    connection = database.connect()
    cursor = connection.cursor()
    registration_hash = generate_hash(registration_id)

    cursor.execute(
        """
        INSERT INTO inspectors(name, registration_hash)
        VALUES(?, ?)        
        """,
        (name, registration_hash),
    )

    connection.commit()
    connection.close()


def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def register_inspection(machine_type, equipment_number, maintenance_inspector, final_result, checklist_items):
    connection = database.connect()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO inspections
            (machine_type, equipment_number, maintenance_inspector, datetime, final_result)
        VALUES (?, ?, ?, ?, ?)
    """, (machine_type, equipment_number, maintenance_inspector, get_current_time(), final_result))

    inspection_id = cursor.lastrowid

    for item in checklist_items:
        cursor.execute("""
            INSERT INTO inspection_items
                (inspection_id, item_name, status, observation)
            VALUES (?, ?, ?, ?)
        """, (inspection_id, item["item_name"], item["status"], item["observation"]))

    connection.commit()
    connection.close()

    return inspection_id


checklist_items = [
    {"item_name": "Tires", "status": "OK", "observation": ""},
    {"item_name": "Cables", "status": "Issue", "observation": ""},
    {"item_name": "Horn", "status": "OK", "observation": ""},
    {"item_name": "Cameras", "status": "Issue", "observation": ""},
    {"item_name": "Emergency buttons", "status": "OK", "observation": ""},
    {"item_name": "Glass", "status": "OK", "observation": ""},
    {"item_name": "Oil", "status": "OK", "observation": ""},
    {"item_name": "Water", "status": "OK", "observation": ""},
]


def list_inspections(equipment_number=None):
    connection = database.connect()
    cursor = connection.cursor()

    query = "SELECT * FROM inspections WHERE 1=1"
    parameters = []

    if equipment_number:
        query += " AND equipment_number = ?"
        parameters.append(equipment_number)

    query += " ORDER BY datetime DESC"

    cursor.execute(query, parameters)
    results = cursor.fetchall()
    connection.close()
    return results


def login(name, registration_id):
    connection = database.connect()
    cursor = connection.cursor()

    registration_id = generate_hash(registration_id)

    cursor.execute("""SELECT * FROM inspectors WHERE name = ? AND registration_hash = ? """, (name, registration_id))
    
    result = cursor.fetchone()
    connection.close()
    return result