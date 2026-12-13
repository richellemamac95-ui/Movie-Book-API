
from fastapi import FastAPI

app = FastAPI(title="Movie and Book API")


@app.get("/")
def home():
    return {
        "message": "Welcome to Movie and Book API",
        "status": "API is running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
