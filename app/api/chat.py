from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from app.services.chat_service import ChatService
from app.services.travel_service import TravelService

router = APIRouter()
chat_service = ChatService()
travel_service = TravelService()

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    travel_suggestions: Optional[dict] = None

@router.post("/message", response_model=ChatResponse)
async def chat_message(request: ChatRequest):
    try:
        result = await chat_service.process_message(request.message, request.conversation_id)
        return ChatResponse(**result)
    except Exception as e:
        print(f"Error in chat processing: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
