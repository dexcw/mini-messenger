# Database functions for import

import sqlite3
from pathlib import Path

db_path = Path(__file__).resolve().parent.parent / "data" / "users.db"

def create_table():
    db = sqlite3.connect(db_path)
    users = db.cursor()

    users.execute("""CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        pass TEXT
    )
    """)
    db.commit()
    db.close()

def create_user(username, passwd):
    db = sqlite3.connect(db_path)
    users = db.cursor()
    users.execute("INSERT INTO users (user, pass) VALUES(?, ?)", (username, passwd))
    db.commit()
    db.close()

def user_exists(username, passwd):
    db = sqlite3.connect(db_path) 
    c = db.cursor()
    c.execute("SELECT * FROM users WHERE user = ?", (username,))
    user_data = c.fetchone()
    if user_data == None:
        db.close()
        return "User dont exists"
    elif user_data[2] != passwd:
        db.close()
        return "Wrong pass"
    else:
        db.close()
        return "User exists"