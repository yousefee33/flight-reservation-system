import sqlite3
import os
import sys


def get_db_path():
   
    if getattr(sys, "frozen", False):
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, "flights.db")


DB_PATH = get_db_path()


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    # make table if it’s not there yet
    cur.execute("""
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            flight_number TEXT,
            departure TEXT,
            destination TEXT,
            date TEXT,
            seat_number TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_reservation(name, flight_number, departure, destination, date, seat_number):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number) VALUES (?,?,?,?,?,?)",
        (name, flight_number, departure, destination, date, seat_number)
    )

    conn.commit()
    conn.close()


def get_all_reservations():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM reservations ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return rows


def get_reservation(res_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM reservations WHERE id=?", (res_id,))
    row = cur.fetchone()
    conn.close()
    return row


def update_reservation(res_id, name, flight_number, departure, destination, date, seat_number):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE reservations SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=? WHERE id=?",
        (name, flight_number, departure, destination, date, seat_number, res_id)
    )

    conn.commit()
    conn.close()


def delete_reservation(res_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM reservations WHERE id=?", (res_id,))
    conn.commit()
    conn.close()
