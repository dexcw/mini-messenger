# Client functions

import asyncio
import websockets

try:
    from database import search_user, add_friend, delete_friend, profile_user
    from auth import main_auth
    from logger import logs
except ModuleNotFoundError:
    from app.database import search_user, add_friend, delete_friend, profile_user
    from app.auth import main_auth
    from app.logger import logs


def commands(choice, need_user, current_user):
    if choice == 3:
        print(profile_user(need_user))
        return

    if search_user(need_user) == "User dont exists":
        print("User dont exists")
        return

    if choice == 1:
        add_friend(need_user, current_user)
    elif choice == 2:
        delete_friend(need_user, current_user)
    elif choice == 4:
        start_chat(current_user, need_user)


def choice_func(user):
    menu_text = (
        f"\nCommands:\n"
        f"1 = add friend | 2 = delete friend | 3 = show profile | 4 = chat with friend\n"
        f"{user} - "
    )

    while True:
        choice = input(menu_text).strip()

        if choice not in ("1", "2", "3", "4"):
            print("Invalid command.")
            continue

        need_user = input(f"Enter friend's username\n{user} - ").strip()
        commands(int(choice), need_user, user)


def start_chat(current_user, friend):
    print("[WARN] Chat is still in development.")
    try:                                                    # WIP
        port = int(input("Enter port (only numbers)\n - ")) # There are many bugs here
    except ValueError:                                      # Also i created only connect to server  
        print("Port must be a number")
        return
    if port <= 1024 or port > 65535:
        print("Invalid port.")
        return
    asyncio.run(connect_server(port, current_user, friend))


async def connect_server(port, user, friend):
    url = f"ws://localhost:{port}"
    async with websockets.connect(url) as websocket:
        user_and_friend = f"{user}:{friend}"
        await websocket.send(user_and_friend)
        await asyncio.Future()

def main_client():
    current_user = main_auth()
    choice_func(current_user)

if __name__ == '__main__':
    main_client()

# meow
