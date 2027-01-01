# WIP

import asyncio
import json

import websockets

try:
    from app.logger import logs
except ModuleNotFoundError:
    from logger import logs

clients = set()
waiting = {}

async def handler(websocket):
    clients.add(websocket)
    user_and_friend = await websocket.recv()
    list_users = user_and_friend.split(":")
    print(list_users)
    if waiting is not None:
        if waiting.get(list_users[1]) == list_users[0]:
            logs(f"User {list_users[0]} start chatting with user {list_users[1]}")
        else:
            waiting[list_users[0]] = list_users[1]
            logs(f"Client connected with username: {list_users[0]}, waited to {list_users[1]}")
    else:
        waiting = {f"{list_users[0]}": f"{list_users[1]}"}
    try:
        await asyncio.Future()
    except websockets.exceptions.ConnectionClosed:
        logs("Client disconnected.")
    finally:
        clients.remove(websocket)


async def main_server():
    try:
        port = int(input("Enter port (only numbers)\n - "))
    except ValueError:
        print("Port must be a number")
        return
    if port <= 1024 or port > 65535:
        print("Invalid port.")
        return
    else:
        logs(f"Received port: {port}")
    # await asyncio.run(start_chat(port))
    async with websockets.serve(handler, "localhost", port) as server:
        logs(f"Server started: ws://localhost:{port}")
        await asyncio.Future()

        
try:
    asyncio.run(main_server())
except KeyboardInterrupt:
    logs("Server stopped")
    print("\nExiting...")