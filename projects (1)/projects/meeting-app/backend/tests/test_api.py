import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_create_meeting():
    response = client.post("/api/v1/meetings", json={
        "title": "Test Meeting",
        "created_user_name": "Test User"
    })
    assert response.status_code == 200
    assert "id" in response.json()
