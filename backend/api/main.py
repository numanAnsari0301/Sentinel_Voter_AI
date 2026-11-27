
from fastapi import FastAPI

# Initialize FastAPI application
app = FastAPI(
    title="Sentinel Voter AI",
    description="AI-assisted, blockchain-backed electronic voting system",
    version="1.0.0"
)

# Root endpoint
@app.get("/")
async def home():
    return {
        "project": "Sentinel Voter AI",
        "message": "Backend is running successfully!",
        "status": "active"
    }

# Health-check endpoint
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "backend"
    }
