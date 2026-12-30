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
        pass TEXT,
        friends TEXT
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

def profile_user(username):
    db = sqlite3.connect(db_path) 
    c = db.cursor()
    c.execute("SELECT * FROM users WHERE user = ?", (username,))
    if search_user(username) == "User has been founded":
        profile_tuple = c.fetchone()
        profile = f"""=== PROFILE {profile_tuple[1]} ===
* |  ID: {profile_tuple[0]}
* |  USERNAME: {profile_tuple[1]}
* |  FRIENDS: {profile_tuple[3]}"""

        db.close()
        return profile
    else:
        db.close()
        return "User dont exists"

def search_user(username):
    db = sqlite3.connect(db_path)
    c = db.cursor()
    c.execute("SELECT user FROM users WHERE user = ?", (username,))
    user = c.fetchone()
    if user == None:
        db.close()
        return "User dont exists"
    else:
        db.close()
        return "User has been founded"

def delete_friend(friend, username):
    if friend == username:
        return "You cant delete yourself from friends"

    db = sqlite3.connect(db_path)
    c = db.cursor()
    c.execute("SELECT user FROM users WHERE user = ?", (friend,))
    user = c.fetchone()
    c.execute("SELECT friends FROM users WHERE user = ?", (friend,))
    user_friends = c.fetchone()

    c.execute("SELECT friends FROM users WHERE user = ?", (username,))
    my_friends = c.fetchone()

    if user is None or my_friends is None:
        print("User dont exists")
        db.close()
        return

    if user_friends[0] != None:
        list_friends = user_friends[0].split(", ")
    else: 
        list_friends = []
    if my_friends[0] != None:
        my_list_friends = my_friends[0].split(", ")
    else:
        my_list_friends = []

    if username in list_friends:
        print("Delete friend...")
        list_friends.remove(username)
        my_list_friends.remove(friend)

        friends = ", ".join(list_friends)
        new_my_friends = ", ".join(my_list_friends)

        c.execute("UPDATE users SET friends = ? WHERE user = ?", (friends, friend))
        c.execute("UPDATE users SET friends = ? WHERE user = ?", (new_my_friends, username))
        db.commit()
        print("Successfully!")
        db.close()
    else:
        print("You aren't still still in friends")
        db.close()


def add_friend(friend, username):
    if friend == username:
        print("You cant add yourself to friends")
        return

    db = sqlite3.connect(db_path)
    c = db.cursor()
    c.execute("SELECT user FROM users WHERE user = ?", (friend,))
    user = c.fetchone()
    c.execute("SELECT friends FROM users WHERE user = ?", (friend,))
    user_friends = c.fetchone()

    c.execute("SELECT friends FROM users WHERE user = ?", (username,))
    my_friends = c.fetchone()

    if user is None or my_friends is None:
        print("User dont exists")
        db.close()
        return

    if user_friends[0] != None:
        list_friends = user_friends[0].split(", ")
    else: 
        list_friends = []
    if my_friends[0] != None:
        my_list_friends = my_friends[0].split(", ")
    else:
        my_list_friends = []

    if username not in list_friends:
        print("Adding to friend...")
        list_friends.append(username)
        my_list_friends.append(friend)

        friends = ", ".join(list_friends)
        new_my_friends = ", ".join(my_list_friends)

        c.execute("UPDATE users SET friends = ? WHERE user = ?", (friends, friend))
        c.execute("UPDATE users SET friends = ? WHERE user = ?", (new_my_friends, username))
        db.commit()
        print("Successfully!")
        db.close()
    else:
        print("You are still in friends")
        db.close()
