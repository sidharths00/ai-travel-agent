from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sys
from pathlib import Path

# Add the parent directory to Python path
sys.path.append(str(Path(__file__).parent.parent))

app = FastAPI(title="AI Travel Agent", description="An intelligent travel planning assistant")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import and include routers
from app.api import chat, travel

app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(travel.router, prefix="/api/travel", tags=["travel"])

@app.get("/")
async def root():
    return {"message": "Welcome to AI Travel Agent API"}
