import sqlite3
from werkzeug.security import generate_password_hash
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'database.db')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    # users
    cur.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password_hash TEXT
    )
    ''')
    # milk_rate
    cur.execute('''
    CREATE TABLE IF NOT EXISTS milk_rate (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        rate INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    # announcements
    cur.execute('''
    CREATE TABLE IF NOT EXISTS announcements (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    # contacts
    cur.execute('''
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        message TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    # insert default admin
    try:
        cur.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)",
                    ('admin', generate_password_hash('adminpass')))
    except Exception:
        pass
    # insert default milk rate
    try:
        cur.execute("INSERT INTO milk_rate (rate) VALUES (?)", (105,))
    except Exception:
        pass
    conn.commit()
    conn.close()
    print('Initialized database at', DB_PATH)

if __name__ == '__main__':
    init_db()