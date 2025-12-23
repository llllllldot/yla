from fastapi import APIRouter, WebSocket

router = APIRouter(tags=["websocket"])

@router.websocket("/stream")
async def stream(websocket: WebSocket):
    await websocket.accept()
    await websocket.send_text("Connected")
