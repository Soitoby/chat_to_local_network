import json
from pathlib import Path
from typing import Optional

import uvicorn
from fastapi import Cookie, FastAPI, Request, Response, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from services import ipAdress, logging, shemas


BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
MESSAGE_FILE = BASE_DIR / "backend" / "data" / "message..json"
MAX_HISTORY_MESSAGES = 100

app = FastAPI()
templating = Jinja2Templates(directory=str(FRONTEND_DIR / "templates"))
app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR / "static")), name="static")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ConnectionManager:
    def __init__(self) -> None:
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket) -> None:
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket) -> None:
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast_json(self, message: dict) -> None:
        disconnected: list[WebSocket] = []
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except RuntimeError:
                disconnected.append(connection)

        for connection in disconnected:
            self.disconnect(connection)


manager = ConnectionManager()


def load_messages() -> list[dict]:
    if not MESSAGE_FILE.exists():
        return []

    try:
        raw_data = json.loads(MESSAGE_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []

    if isinstance(raw_data, list):
        return [message for message in raw_data if isinstance(message, dict)]

    if isinstance(raw_data, dict):
        messages = []
        for username, payload in raw_data.items():
            if not isinstance(payload, dict):
                continue
            messages.append(
                {
                    "user": username,
                    "text": payload.get("message", ""),
                    "time": payload.get("time", ""),
                }
            )
        return messages

    return []


def save_messages(messages: list[dict]) -> None:
    MESSAGE_FILE.parent.mkdir(parents=True, exist_ok=True)
    MESSAGE_FILE.write_text(
        json.dumps(messages[-MAX_HISTORY_MESSAGES:], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


@app.get("/")
def redirect_to_signup() -> RedirectResponse:
    return RedirectResponse("/singup")


@app.get("/singup")
def home(request: Request):
    return templating.TemplateResponse(
        request=request,
        name="singup.html",
        context={"request": request},
    )


@app.get("/chats")
def chats(request: Request, username: Optional[str] = Cookie(None)):
    if not username:
        return RedirectResponse("/singup")

    return templating.TemplateResponse(
        request=request,
        name="chats.html",
        context={
            "request": request,
            "username": username,
            "messages": load_messages(),
        },
    )


@app.get("/hello")
async def read_user(username: Optional[str] = Cookie(None)):
    if username:
        return {"message": f"Привет, {username}!"}
    return {"message": "Я тебя не знаю, куки пусты"}


@app.post("/register_user")
async def receive_data(data: shemas.Register, response: Response):
    logging.get_logger().info(f"user {data.name} singup")
    response.set_cookie(
        key="username",
        value=getattr(data, "name", None),
        max_age=3600,
        httponly=True,
        samesite="lax",
    )
    return {"status": "registered", "name": getattr(data, "name", None)}


@app.websocket("/ws")
async def websocket_chat(websocket: WebSocket):
    await manager.connect(websocket)

    try:
        await websocket.send_json(
            {"type": "history", "messages": load_messages()[-MAX_HISTORY_MESSAGES:]}
        )

        while True:
            payload = await websocket.receive_json()
            message = {
                "user": payload.get("user", "Гость"),
                "text": payload.get("text", "").strip(),
                "time": payload.get("time", ""),
            }

            if not message["text"]:
                continue

            messages = load_messages()
            messages.append(message)
            save_messages(messages)
            await manager.broadcast_json({"type": "message", "message": message})
    except WebSocketDisconnect:
        manager.disconnect(websocket)


if __name__ == "__main__":
    port = 9999
    host = "0.0.0.0"
    logging.get_logger().info(
        f"Starting server on http://{ipAdress.get_ip_address()}:{port}"
    )
    uvicorn.run("main:app", host=host, port=port, reload=True)
