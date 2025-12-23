import uvicorn
import os
import sys

# Добавляем текущую папку в путь Python
sys.path.insert(0, os.getcwd())

if __name__ == "__main__":
    print("Starting Meeting Recorder API...")
    uvicorn.run(
        "app:app",
        host="127.0.0.1",
        port=8000,
        reload=False,  # Без перезагрузки
        log_level="info"
    )
