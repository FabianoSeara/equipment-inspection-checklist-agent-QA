import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "inspections.db")

def connect():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def create_inspections_table():
    connection = connect()
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS inspections(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    machine_type TEXT NOT NULL,
    equipment_number TEXT NOT NULL,
    maintenance_inspector TEXT NOT NULL,
    datetime TEXT NOT NULL,
    final_result TEXT)
    """)

    connection.commit()
    connection.close()


def create_inspection_items_table():
    connection = connect()
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS inspection_items(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    inspection_id INTEGER NOT NULL,
    item_name TEXT NOT NULL,
    status TEXT NOT NULL,
    observation TEXT,
    FOREIGN KEY (inspection_id) REFERENCES inspections (id)
        )
    """)

    connection.commit()
    connection.close()


def create_inspectors_table():
    connection = connect()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inspectors(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        registration_hash TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()