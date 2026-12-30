# User authentication and registration functions

try:
    from app.database import *
except ModuleNotFoundError:
    from database import *

def registration():
    global username, passwd
    username = input("Enter your username\n - ")
    passwd = input("Enter your password\n - ")
    status = user_exists(username, passwd)
    if status == "User exists":
        print("User exists. Redirecting to log in...")
        log_in()
    elif status == "Wrong pass":
        print("User exists. Redirecting to log in...")
        log_in()
    else:
        print("You have been registrate an account.")
        create_user(username, passwd)

def log_in():
    global username, passwd
    username = str(input("Enter username\n - "))
    passwd = input("Enter password\n - ")
    status = user_exists(username, passwd)
    if status == "User dont exists":
        print("User dont exists. Redirecting to registration...")
        registration()
    elif status == "Wrong pass":
        print("Wrong password. ")
    else:
        print("You have been log into account.")
        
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

def main():
    reg_or_log()
    # create_table()
    # create_user("Admin", 1) # Uncomment this for create new admin
if __name__ == "__main__":
    main()

# Meow