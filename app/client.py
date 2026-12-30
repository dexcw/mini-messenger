# Client functions

# import asyncio
# import websockets
try:
    from database import search_user, add_friend, delete_friend, profile_user
    from auth import main_auth
except ModuleNotFoundError:
    from app.database import search_user, add_friend, delete_friend, profile_user
    from app.auth import main_auth

if __name__ == "__main__":
    current_user = main_auth()

def commands(choice, need_user):
    if choice == 1:
        answer = search_user(need_user)
        if answer == "User dont exists":
            print("User dont exists")
        elif answer == "User has been founded":
            add_friend(need_user, current_user)
    if choice == 2:
        answer = search_user(need_user)
        if answer == "User dont exists":
            print("User dont exists")
        elif answer == "User has been founded":
            delete_friend(need_user, current_user)
    if choice == 3:
        print(profile_user(need_user))

def choice_func(user):
    need_user = input(f"Enter username for work\n{user} - ")
    choice = int(input(f"""Commands: 1 = add friend | 2 = delete friend | 3 = show profile\n{user} - """))
    if choice == 1:
        commands(choice, need_user)
    elif choice == 2:
        commands(choice, need_user)
    elif choice == 3:
        commands(choice, need_user)

if __name__ == "__main__":
    choice_func(current_user)

def main():
    current_user = main_auth()
    choice_func(current_user)

# meow