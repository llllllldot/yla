from fastapi import FastAPI, WebSocket

app = FastAPI()

@app.get("/")
def get_root():
    return {"message": "Root endpoint"}

@app.post("/api/v1/meetings")
def post_create_meeting():
    return {"message": "Create meeting"}

@app.get("/api/v1/meetings")
def get_list_meetings():
    return {"message": "List meetings"}

@app.get("/api/v1/meetings/{meeting_id}")
def get_meeting_by_id(meeting_id: str):
    return {"message": f"Get meeting {meeting_id}"}

@app.websocket("/stream")
async def websocket_stream(websocket: WebSocket):
    await websocket.accept()
    await websocket.send_text("WebSocket connected")

print("API with 5 endpoints created")
