import os
from dotenv import load_dotenv
load_dotenv()
class Settings:
    APP_NAME = "Meeting Recorder API"
    DATABASE_URL = "sqlite:///./data/app.db"
    DATA_DIR = "./data"
    MEETINGS_DIR = "./data/meetings"
    TEMP_DIR = "./data/temp"
    LOG_LEVEL = "INFO"
settings = Settings()
