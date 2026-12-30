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
    try:
        await asyncio.Future()
    except websockets.exceptions.ConnectionClosed:
        await logs("Client disconnected.")
    finally:
        clients.remove(websocket)

async def main_server(port):
    async with websockets.serve(handler, "localhost", 8100):
        await logs("Server started: ws://localhost:8100")
        await asyncio.Future()