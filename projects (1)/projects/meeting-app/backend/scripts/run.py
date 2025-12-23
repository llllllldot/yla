#!/usr/bin/env python3
import subprocess
import sys

def main():
    """Запуск сервера разработки"""
    subprocess.run([
        sys.executable, "-m", "uvicorn",
        "main:app",
        "--host", "127.0.0.1",
        "--port", "8000",
        "--reload"
    ])

if __name__ == "__main__":
    main()
