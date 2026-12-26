
from fastapi import FastAPI
from backend.config import get_public_config

app = FastAPI(
    title="NEXTRA AI",
    description="AI Stock Analysis and Paper Trading Platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "name": "NEXTRA AI",
        "message": "AI Stock Intelligence System",
        "mode": "PAPER",
        "status": "Online"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "NEXTRA AI Backend"
    }

@app.get("/api/config")
def configuration():
    return get_public_config()
