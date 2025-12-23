from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def f1(): return {"e": 1}

@app.post("/api/v1/meetings")
def f2(): return {"e": 2}

@app.get("/api/v1/meetings")
def f3(): return {"e": 3}

@app.get("/api/v1/meetings/{id}")
def f4(id: str): return {"e": 4, "id": id}

from fastapi import WebSocket
@app.websocket("/stream")
async def f5(ws: WebSocket):
    await ws.accept()
    await ws.send_text("ok")

print("5 endpoints created")
