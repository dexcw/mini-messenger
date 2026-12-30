# WIP

import asyncio
import websockets
from app.logger import logs

clients = set()

async def handler(websocket):
    logs("Client connected.")
    clients.add(websocket)
    # try:
    #     async for message in websocket:
    #         logs(f"Received: {message}")
    # except websockets.exceptions.ConnectionClosed:
    #     logs("Client disconnected.")
    # finally:
    #     clients.remove(websocket)

async def main():
    async with websockets.serve(handler, "localhost", 8100):
        logs("Server started: ws://localhost:8100")
        await asyncio.Future()