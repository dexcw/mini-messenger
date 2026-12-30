# User authentication and registration functions

try:
    from app.database import *
except ModuleNotFoundError:
    from database import *

def registration():
    while True:
        username = input("Enter your username\n - ")
        if len(username) > 16 or len(username) < 3:
            print("Username must be 3 to 16 characters long.")
            continue
        passwd = input("Enter your password\n - ")
        status = user_exists(username, passwd)
        if status == "User exists":
            print("User exists. Redirecting to log in...")
            return log_in()
        elif status == "Wrong pass":
            print("User exists. Redirecting to log in...")
            return log_in()
        else:
            print("You have been registrate an account.")
            create_user(username, passwd)
            return username


def log_in():
    while True:
        username = input("Enter username\n - ")
        passwd = input("Enter password\n - ")
        status = user_exists(username, passwd)
        
        if status == "User dont exists":
            print("User dont exists. Redirecting to registration...")
            return registration()
        elif status == "Wrong pass":
            print("Wrong password. Try again.")
        else:
            print("You have been log into account.")
            return username
        
def reg_or_log():
    while True:
        ans = input("Do you want to registrate an account or log in account? [REG or LOG]\n - ").strip().lower()
        if ans == "reg":
            return registration()
            break
        elif ans == "log":
            return log_in()
            break
        else:
            print("Only REG or LOG.")

def main_auth():
    return reg_or_log() 
    # create_table() # Uncomment this for create table(if not exists)
    # create_user("Admin", 1) # Uncomment this for create new admin
if __name__ == "__main__":
    main_auth()

# Meow