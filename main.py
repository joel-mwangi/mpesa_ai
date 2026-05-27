# main.py — FastAPI entry point
# Routes: GET /, POST /pay, POST /webhook, POST /analyze, POST /chat

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI(title="AI M-Pesa Financial Assistant")

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def root():
    return FileResponse("frontend/index.html")


# TODO Month 2: import and register payment, webhook, analyze, chat routes
