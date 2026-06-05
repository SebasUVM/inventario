import sqlite3

DB_PATH = "/home/Sebastian456/inventario/database.db"

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
