from fastapi import FastAPI
from app.routes import router
app = FastAPI(
    title="Noma WhatsApp Backend",
    version="1.0.0"
)
app.include_router(router)
@app.get("/")
def home():
    return {
        "status": "running",
        "message": "Noma WhatsApp Backend is running!"
    }
