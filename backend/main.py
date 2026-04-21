import os

from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import sys
import logging
from services import ipAdress,logging

app = FastAPI()
templating = Jinja2Templates(directory="frontend/templates")
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")
# Разрешаем CORS для всех источников (можно ограничить по необходимости)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home(request: Request):
    return templating.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "message": "hello"
        }
    )
app.post("/api/data")
def receive_data(data: dict):
    return {"status": "success", "received": data}
    
    
    
if __name__ == "__main__":
    # Важно: host="0.0.0.0" делает сервер видимым в сети
    # Используйте порт 8000, чтобы избежать конфликта с AirPlay на Mac (порт 5000)
    port = 9999
    logging.get_logger().info(f"Starting server on http://{ipAdress.get_ip_address()}:{port}")
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)