import os
from config import settings

def ensure_data_dirs() -> None:
    os.makedirs(settings.DATA_DIR, exist_ok=True)
    os.makedirs(settings.MEETINGS_DIR, exist_ok=True)
    os.makedirs(settings.TEMP_DIR, exist_ok=True)
