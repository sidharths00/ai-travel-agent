from openai import AsyncOpenAI
from app.config import get_settings
from typing import Optional, Dict, List
import json
from datetime import datetime, date
import httpx
from app.services.travel_service import TravelService

settings = get_settings()

class ChatService:
    def __init__(self):
        # Create a custom httpx client without proxies
        http_client = httpx.AsyncClient(
            base_url="https://api.openai.com/v1",
            follow_redirects=True
        )
        
        self.client = AsyncOpenAI(
            api_key=settings.OPENAI_API_KEY,
            http_client=http_client
        )
        self.travel_service = TravelService()
        self.conversations = {}
        self.system_prompt = """You are an AI travel agent assistant. Help users plan their trips by:
1. Understanding their travel preferences and requirements
2. Suggesting flights and accommodations based on real-time data
3. Providing local recommendations and travel tips

Extract travel information from user messages and format it as JSON with the following fields:
- destination: IATA code or city name
- origin: IATA code or city name (default to NYC if not specified)
- dates: {departure: YYYY-MM-DD, return: YYYY-MM-DD}
- travelers: number of travelers (default to 1)
- budget: maximum price per person (optional)
- preferences: list of preferences (e.g., ["direct flights", "luxury hotels"])

Be friendly, professional, and always prioritize the user's preferences."""

    async def _extract_travel_info(self, conversation: List[Dict]) -> Optional[Dict]:
        """Extract travel information from the conversation."""
        try:
            # Combine recent messages for context
            recent_messages = conversation[-3:]  # Last 3 messages
            conversation_text = " ".join([msg["content"] for msg in recent_messages])
            
            # Use OpenAI to extract structured travel information
            response = await self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{
                    "role": "system",
                    "content": "Extract travel information from the conversation and return it as a JSON object with destination, origin, dates (departure, return), travelers, budget, and preferences. Use null for missing values. Format dates as YYYY-MM-DD."
                }, {
                    "role": "user",
                    "content": conversation_text
                }],
                temperature=0.0
            )
            
            # Parse the response
            travel_info = json.loads(response.choices[0].message.content)
            return travel_info if any(travel_info.values()) else None
            
        except Exception as e:
            print(f"Error extracting travel info: {str(e)}")
            return None

    async def process_message(self, message: str, conversation_id: str = None) -> dict:
        if not conversation_id or conversation_id not in self.conversations:
            conversation_id = str(len(self.conversations))
            self.conversations[conversation_id] = [{"role": "system", "content": self.system_prompt}]

        # Add user message to conversation
        self.conversations[conversation_id].append({"role": "user", "content": message})

        try:
            # Extract travel information from the conversation
            travel_info = await self._extract_travel_info(self.conversations[conversation_id])
            
            # Get travel suggestions if we have enough information
            travel_suggestions = None
            if travel_info and travel_info.get('destination') and travel_info.get('dates', {}).get('departure'):
                travel_suggestions = await self.travel_service.get_suggestions(travel_info)

            # Get response from OpenAI with travel suggestions
            messages = self.conversations[conversation_id].copy()
            if travel_suggestions:
                messages.append({
                    "role": "system",
                    "content": f"Here are the real-time travel suggestions:\n{json.dumps(travel_suggestions, indent=2)}\n\nUse this data to provide accurate information about available flights and hotels."
                })

            response = await self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )

            # Extract and save assistant's response
            assistant_message = response.choices[0].message.content
            self.conversations[conversation_id].append({"role": "assistant", "content": assistant_message})

            return {
                "response": assistant_message,
                "conversation_id": conversation_id,
                "travel_suggestions": travel_suggestions
            }

        except Exception as e:
            error_msg = str(e)
            print(f"Error in chat processing: {error_msg}")
            
            if "insufficient_quota" in error_msg:
                return {
                    "response": "I apologize, but the API key has exceeded its quota. Please contact the administrator to update the API key.",
                    "conversation_id": conversation_id,
                    "travel_suggestions": None
                }
            elif "invalid_request_error" in error_msg:
                return {
                    "response": "I apologize, but there was an issue with the API configuration. Please contact the administrator.",
                    "conversation_id": conversation_id,
                    "travel_suggestions": None
                }
            else:
                return {
                    "response": f"I apologize, but I encountered an error: {error_msg}",
                    "conversation_id": conversation_id,
                    "travel_suggestions": None
                }
