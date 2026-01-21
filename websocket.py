import asyncio
from curl_cffi.requests import WebSocket
async def ws_demo():
    ws=WebSocket("wss://echo.websocket.events")
    for i in range(3):
        await ws.send(f"Message {i}")
        msg = await ws.recv()
        print("Received:", msg)

asyncio.run(ws_demo())
