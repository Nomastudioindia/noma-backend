from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Noma WhatsApp Backend is running!"
    }