from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        self.connections = {}


    async def connect(self, username, websocket: WebSocket):
        await websocket.accept()
        self.connections[username]=websocket


    def disconnect(self, username):
        self.connections.pop(username, None)


    async def send_personal(self, username, message):
        if username in self.connections:
            await self.connections[username].send_text(message)


    async def broadcast(self, message):
        for ws in self.connections.values():
            await ws.send_text(message)


    def get_online_users(self):
        return list(self.connections.keys())


manager = ConnectionManager()