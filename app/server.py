# WIP

import asyncio
import websockets
try:
    from app.logger import logs
except ModuleNotFoundError:
    from logger import logs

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