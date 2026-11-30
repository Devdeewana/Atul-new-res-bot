import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    API_ID = int(os.getenv("API_ID", 0))
    API_HASH = os.getenv("API_HASH", "")
    BOT_TOKEN = os.getenv("BOT_TOKEN", "")
    SESSION_STRING = os.getenv("SESSION_STRING", "")
    MONGO_URI = os.getenv("MONGO_URI", "")
    OWNER_ID = int(os.getenv("OWNER_ID", 0))
    LOG_CHANNEL = int(os.getenv("LOG_CHANNEL", 0))
    FREE_DAILY_LIMIT = 50

    @classmethod
    def validate(cls):
        """Startup par check karega ki saari zaroori keys .env mein hain ya nahi"""
        missing = []
        if not cls.API_ID: missing.append("API_ID")
        if not cls.API_HASH: missing.append("API_HASH")
        if not cls.BOT_TOKEN: missing.append("BOT_TOKEN")
        if not cls.MONGO_URI: missing.append("MONGO_URI")
        if not cls.OWNER_ID: missing.append("OWNER_ID")
        if not cls.LOG_CHANNEL: missing.append("LOG_CHANNEL")
        
        if missing:
            raise ValueError(f"❌ Missing required environment variables: {', '.join(missing)}")
