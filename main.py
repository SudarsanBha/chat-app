from fastapi import FastAPI, Form, WebSocket, WebSocketDisconnect
from auth import create_token, verify_token
from fastapi.middleware.cors import CORSMiddleware
from websocket import manager
import json
from database import engine,SessionLocal
from models import Base, Message
from crud import get_messages


app = FastAPI()

# Create DB tables
Base.metadata.create_all(bind=engine)

app.add_middleware(CORSMiddleware,
                   allow_origins=["http://127.0.0.1:5500"],
                   allow_credentials=True,
                   allow_methods=["*"],
                   allow_headers=["*"],
                   )

@app.get("/")
def home():
    return {"message": "chat app running"}


@app.post("/login")
def login(username: str = Form(),
          password: str = Form()):
    if username and password:
        token = create_token(username)
        return {"token": token}

    return {"error": "Invalid credentials"}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket, token: str):
    payload = verify_token(token)

    if not payload:
        await websocket.close()
        return

    username = payload["sub"]

    await manager.connect(username, websocket)
    # await manager.broadcast(f"{username} joined")

    db = SessionLocal()

    # Get last 20 messages
    messages = db.query(Message).order_by(Message.timestamp.desc()).limit(20).all()

    # Reverse to show oldest first
    messages = messages[::-1]

    # Send history to user
    for msg in messages:
        await websocket.send_text(json.dumps({
            "type": "history",
            "from": msg.sender,
            "message": msg.content,
            "to": msg.receiver
        }))

    await manager.broadcast(json.dumps({
        "type": "status",
        "message": f"{username} joined!!"
    }))

    await manager.broadcast(json.dumps({
        "type": "users",
        "users": manager.get_online_users()
    }))

    try:
        while True:
            '''
            message = await websocket.receive_text()
            await manager.broadcast(f"{username}: {message}")
            '''
            """
            data = json.loads(await websocket.receive_text())
            """
            data = json.loads(await websocket.receive_text())

            if data.get("type") == "typing":
                await manager.broadcast(json.dumps({
                    "type": "typing",
                    "user": username,
                    "status": data.get("status")
                }))
                continue

            msg = data.get("message")
            to = data.get("to")

            if to == "all":
                #Save to DB
                message = Message(
                    sender = username,
                    receiver = to if to else "all",
                    content = msg
                )

                db.add(message)
                db.commit()

                # send message
                #await manager.broadcast(f"{username} (all):{msg}")
                await manager.broadcast(json.dumps({
                    "type": "message",
                    "from": username,
                    "message": msg
                }))
            else:
                # save to db
                message = Message(
                    sender = username,
                    receiver = to,
                    content = msg
                )

                db.add(message)
                db.commit()

                # send private message
                #await manager.send_personal(to, f"{username} (private): {msg}")
                await manager.send_personal(to, json.dumps({
                    "type": "private",
                    "from": username,
                    "message": msg
                }))


    except WebSocketDisconnect:
        manager.disconnect(username)
        db.close()
        #if not manager.has_connections(username):
            # await manager.broadcast(f"{username} left!!")
        await manager.broadcast(json.dumps({
                "type": "status",
                "message": f"{username} left"
            }))

        await manager.broadcast(json.dumps({
                "type": "users",
                "users": manager.get_online_users()
            }))
        

@app.get("/me")

def me(token: str):
    return verify_token(token)

@app.get("/messages")
def read_messages():
    return get_messages()