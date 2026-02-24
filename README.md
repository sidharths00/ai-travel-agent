# AI Travel Agent

An AI-powered travel planning assistant that helps you plan trips through natural conversation. Chat with the agent to get real-time flight and hotel recommendations tailored to your preferences.

## Features

- **Conversational trip planning** — Natural language chat interface powered by GPT-3.5-turbo
- **Real-time flight search** — Live flight availability via the Amadeus API
- **Real-time hotel search** — Hotel recommendations with pricing for any destination
- **Conversation history** — Context-aware responses throughout your planning session
- **Personalized recommendations** — Suggestions based on your stated preferences and budget

## Tech Stack

### Backend
- **FastAPI** — Python web framework
- **Uvicorn** — ASGI server
- **OpenAI API** — GPT-3.5-turbo for conversational AI
- **Amadeus API** — Real-time flight and hotel data
- **SQLAlchemy** — ORM (SQLite by default, PostgreSQL supported)
- **Pydantic** — Data validation and settings management

### Frontend
- **React 18** with TypeScript
- **Vite** — Build tool and dev server
- **Material-UI (MUI)** — Component library
- **React Router** — Client-side routing

## Prerequisites

- Python 3.10+
- Node.js 16+
- npm
- An [OpenAI API key](https://platform.openai.com/)
- An [Amadeus API key](https://developers.amadeus.com/) (client ID + secret)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/sidharths00/ai-travel-agent.git
cd ai-travel-agent
```

### 2. Backend setup

Create and activate a virtual environment:

```bash
# Using venv
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Or using Conda
conda env create -f environment.yml
conda activate travel-agent
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your-openai-api-key
AMADEUS_API_KEY=your-amadeus-client-id
AMADEUS_API_SECRET=your-amadeus-client-secret
DATABASE_URL=sqlite:///./travel_agent.db
DEBUG=True
```

### 3. Frontend setup

```bash
cd frontend
npm install
```

## Running the Application

### Start the backend

From the project root (with your virtual environment activated):

```bash
uvicorn app.main:app --reload --port 8001
```

The API will be available at `http://localhost:8001`.

### Start the frontend

In a new terminal:

```bash
cd frontend
npm run dev
```

The app will be available at `http://localhost:3000`.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/chat/message` | Send a message to the AI travel agent |
| `POST` | `/api/travel/flights/search` | Search for available flights |
| `POST` | `/api/travel/hotels/search` | Search for available hotels |

Full interactive API docs available at `http://localhost:8001/docs`.

### Chat request example

```json
POST /api/chat/message
{
  "message": "I want to fly from San Francisco to Tokyo in March for 10 days",
  "conversation_id": "optional-session-id"
}
```

## Project Structure

```
ai-travel-agent/
├── app/                    # FastAPI backend
│   ├── main.py             # App initialization and CORS config
│   ├── config.py           # Environment variable settings
│   ├── api/
│   │   ├── chat.py         # Chat endpoint
│   │   └── travel.py       # Flight and hotel endpoints
│   └── services/
│       ├── chat_service.py     # OpenAI integration and conversation logic
│       └── travel_service.py   # Amadeus API integration
├── frontend/               # React TypeScript frontend
│   ├── src/
│   │   ├── App.tsx
│   │   ├── components/
│   │   │   ├── Chat.tsx              # Chat UI
│   │   │   └── TravelSuggestions.tsx # Flight/hotel results display
│   │   ├── types.ts        # TypeScript interfaces
│   │   └── config.ts       # API base URL config
│   └── vite.config.ts
├── requirements.txt
├── environment.yml
└── .env.example
```

## Troubleshooting

**Port already in use:**
```bash
lsof -ti:8001 | xargs kill -9  # backend
lsof -ti:3000 | xargs kill -9  # frontend
```

**OpenAI / Amadeus errors:**
- Double-check your API keys in `.env`
- Amadeus free-tier keys use the test environment — make sure you're using test credentials for development

**Module not found:**
- Ensure your virtual environment is activated
- Re-run `pip install -r requirements.txt`

## Support

Open an issue on GitHub for bugs or feature requests.
