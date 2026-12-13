import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).with_name("network_inventory.db")

def get_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS devices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            ip_address TEXT NOT NULL,
            device_type TEXT NOT NULL,
            location TEXT,
            status TEXT NOT NULL DEFAULT 'Active'
        )''')
        if conn.execute("SELECT COUNT(*) FROM devices").fetchone()[0] == 0:
            conn.executemany(
                "INSERT INTO devices (name, ip_address, device_type, location, status) VALUES (?, ?, ?, ?, ?)",
                [
                    ("Core-Router-01", "192.168.1.1", "Router", "Main Office", "Active"),
                    ("Access-Switch-01", "192.168.1.2", "Switch", "Floor 1", "Active"),
                    ("Firewall-01", "192.168.1.254", "Firewall", "Server Room", "Maintenance")
                ])
