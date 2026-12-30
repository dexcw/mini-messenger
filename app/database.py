# WIP

import sqlite3

def registration():
    global username, passwd
    username = input("Enter your username\n - ")
    passwd = input("Enter your password\n - ")

def log_in():
    global username, passwd
    username = str(input("Enter username\n - "))
    passwd = int(input("Enter password\n - "))
    db = sqlite3.connect('../data/users.db') 
    c = db.cursor()
    c.execute("SELECT * FROM users WHERE user = ? AND pass = ?", (username, passwd))
    user_data = c.fetchone()
    if user_data == None:
        print("This account not exist. Redirecting to registration...")
        db.close()
        registration()

def reg_or_log():
    while True:
        ans = input("Do you want to registrate an account or log in account? [REG or LOG]\n - ").strip().lower()
        if ans == "reg":
            registration()
            break
        elif ans == "log":
            log_in()
            break
        else:
            print("Only REG or LOG.")

reg_or_log()

db = sqlite3.connect('../data/users.db')
users = db.cursor()

users.execute("""CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    pass TEXT
 )
""")

users.execute("INSERT INTO users (user, pass) VALUES(?, ?)", (username, passwd))

db.commit()

db.close()