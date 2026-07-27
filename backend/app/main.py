from fastapi import FastAPI

from app.core.config import Settings
from app.core.logging import setup_logging

settings = Settings()
app = FastAPI(title="MVR AI Engine MVP")

setup_logging(settings)

@app.get("/health")
async def health():
    return {"status": "ok"}
