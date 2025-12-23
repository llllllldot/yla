import os
from fastapi import FastAPI, WebSocket, HTTPException
from pydantic import BaseModel
from typing import Optional
import uuid
from datetime import datetime

# Create app
app = FastAPI(title="Meeting Recorder API")

# Create folders
os.makedirs("./data", exist_ok=True)
os.makedirs("./data/meetings", exist_ok=True)
os.makedirs("./data/temp", exist_ok=True)

# Models
class MeetingCreate(BaseModel):
    title: str
    created_user_name: str
    user_id: Optional[str] = None

# Database setup
try:
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    from models import Base
    
    engine = create_engine("sqlite:///./data/app.db", connect_args={"check_same_thread": False})
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    @app.on_event("startup")
    def startup():
        Base.metadata.create_all(bind=engine)
        print("Database tables created")
except:
    print("Database setup skipped")

# Endpoints
@app.get("/")
def root():
    return {
        "app": "Meeting Recorder API",
        "version": "1.0",
        "status": "running"
    }

@app.post("/api/v1/meetings")
def create_meeting(meeting: MeetingCreate):
    meeting_id = str(uuid.uuid4())
    return {
        "id": meeting_id,
        "title": meeting.title,
        "created_user_name": meeting.created_user_name,
        "user_id": meeting.user_id,
        "created_at": datetime.utcnow().isoformat(),
        "status": "recording"
    }

@app.get("/api/v1/meetings")
def list_meetings():
    return [
        {
            "id": "1",
            "title": "Test Meeting 1",
            "status": "completed"
        },
        {
            "id": "2",
            "title": "Test Meeting 2",
            "status": "recording"
        }
    ]

@app.get("/api/v1/meetings/{meeting_id}")
def get_meeting(meeting_id: str):
    if not meeting_id:
        raise HTTPException(status_code=400, detail="Meeting ID required")
    return {
        "id": meeting_id,
        "title": f"Meeting {meeting_id}",
        "status": "completed",
        "details": "Full meeting details here"
    }

@app.websocket("/stream")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            await websocket.send_text(f"Echo: {data}")
    except:
        print("WebSocket disconnected")

print("=" * 50)
print("Meeting API started successfully")
print("Endpoints: GET /, POST /api/v1/meetings, GET /api/v1/meetings,")
print("           GET /api/v1/meetings/{id}, WebSocket /stream")
print("=" * 50)
