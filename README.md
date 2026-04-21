# College Chat

Minimal FastAPI chat application with a simple frontend, WebSocket messaging, shared message history, mobile support, dark theme, and LAN access from other devices.

## Features

- FastAPI backend with Jinja2 templates
- Shared global chat via WebSocket
- Message history stored in `backend/data/message..json`
- Access from other devices in the same local network
- Responsive UI for desktop and mobile
- Light and dark theme switch
- File-only logging

## Project Structure

```text
backend/
  main.py                     # FastAPI app and WebSocket chat logic
  data/
    message..json             # Stored message history
  services/
    ipAdress/__init__.py      # Local IP helper
    logging/__init__.py       # File logger
    shemas/__init__.py        # Pydantic schemas

frontend/
  templates/
    singup.html               # Name entry page
    chats.html                # Chat page
  static/
    style/
      style.css
      signup.css
    script/
      singup.js

requirements.txt
README.md
```

## Requirements

- Python 3.12+ recommended
- `pip`

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

From the project root:

```bash
cd backend
python3 main.py
```

The server starts on:

```text
http://0.0.0.0:9999
```

In the log file you will also see the local IP address, for example:

```text
http://192.168.1.15:9999
```

## Open From Another Device

1. Make sure the device is connected to the same Wi-Fi or local network.
2. Start the server on your computer.
3. Open the local IP address in the browser of another device:

```text
http://YOUR_LOCAL_IP:9999
```

Example:

```text
http://192.168.1.15:9999
```

## Routes

- `GET /` -> redirects to `/singup`
- `GET /singup` -> page for entering username
- `POST /register_user` -> saves username in cookie
- `GET /chats` -> main chat page
- `WebSocket /ws` -> realtime messaging channel

## Logging

Application logs are written only to files in:

```text
logging/
```

A log file is created per day, for example:

```text
logging/2026-04-21.txt
```

Logs are not printed to the terminal.

## Message Storage

Chat history is stored in:

```text
backend/data/message..json
```

The application keeps the latest 100 messages in storage.

## Current Stack

- FastAPI
- Uvicorn
- Jinja2
- WebSocket
- HTML/CSS/JavaScript

## Notes

- The app currently uses one global chat room.
- Username is stored in a cookie after registration.
- CORS is open for development: `allow_origins=["*"]`.
- The `/singup` path name is kept as-is because it is already used in the project.
