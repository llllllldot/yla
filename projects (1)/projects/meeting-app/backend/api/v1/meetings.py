from fastapi import APIRouter

router = APIRouter(prefix="/meetings", tags=["meetings"])

@router.get("/")
def list_meetings():
    return {"meetings": []}

@router.post("/")
def create_meeting():
    return {"id": "test-id", "status": "created"}
