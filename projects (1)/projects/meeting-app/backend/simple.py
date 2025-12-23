from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API is working"}

@app.get("/test")
def test():
    return {"test": "ok"}

@app.post("/create")
def create():
    return {"created": True}

print("Simple API ready")
