
from fastapi import FastAPI

app = FastAPI(
    title="ResolveHub",
    description="Complaint and Service Management Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to ResolveHub"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ResolveHub"
    }
