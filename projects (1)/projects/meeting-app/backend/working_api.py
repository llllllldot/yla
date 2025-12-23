import logging
from fastapi import FastAPI, APIRouter, WebSocket
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase

# ===== ????????? =====
APP_NAME = "Meeting Recorder API"
DATABASE_URL = "sqlite:///./data/app.db"

# ===== ????????????? =====
# ?????
os.makedirs("./data/meetings", exist_ok=True)
os.makedirs("./data/temp", exist_ok=True)

# ???????????
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info("?????? ???????????...")

# ???? ??????
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

class Base(DeclarativeBase):
    pass

# ??????? ???????
Base.metadata.create_all(bind=engine)
logger.info("???? ?????? ????????????????")

# ===== ??????? =====
# Meetings router
meetings_router = APIRouter(prefix="/api/v1/meetings", tags=["meetings"])

@meetings_router.get("")
def list_meetings():
    return {"meetings": []}

@meetings_router.post("")
def create_meeting():
    return {"id": "123", "title": "???????? ???????", "status": "created"}

@meetings_router.get("/{meeting_id}")
def get_meeting(meeting_id: str):
    return {"id": meeting_id, "title": "????"}

# WebSocket router
ws_router = APIRouter(tags=["websocket"])

@ws_router.websocket("/stream")
async def stream(websocket: WebSocket):
    await websocket.accept()
    logger.info("WebSocket ?????????")
    try:
        while True:
            data = await websocket.receive_text()
            await websocket.send_text(f"Echo: {data}")
    except Exception as e:
        logger.info(f"WebSocket ????????: {e}")

# ===== ?????????? =====
app = FastAPI(title=APP_NAME)

@app.get("/")
def root():
    return {"message": "Meeting Recorder API", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "ok"}

# ?????????? ???????
app.include_router(meetings_router)
app.include_router(ws_router)

logger.info(f"?????? ?????: http://127.0.0.1:8000")

# ===== ?????? =====
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
