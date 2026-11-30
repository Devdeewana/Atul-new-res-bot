import time
from motor.motor_asyncio import AsyncIOMotorClient
from config import Config

client = AsyncIOMotorClient(Config.MONGO_URI, serverSelectionTimeoutMS=5000)
db = client['restricted_saver_bot']
users_col = db['users']
settings_col = db['settings']

async def validate_connection():
    """Startup par MongoDB connection check karega"""
    try:
        await client.admin.command("ping")
        return True
    except Exception as e:
        print(f"❌ MongoDB Connection Failed: {e}")
        return False

async def add_user(user_id):
    user_id = int(user_id)
    user = await users_col.find_one({"user_id": user_id})
    if not user:
        await users_col.insert_one({
            "user_id": user_id, 
            "premium": False, 
            "premium_expiry": 0,
            "daily_usage": 0,
            "last_reset": int(time.time()),
            "session_string": None
        })

async def get_user(user_id):
    user_id = int(user_id)
    user = await users_col.find_one({"user_id": user_id})
    if not user:
        return {"premium": False, "daily_usage": 0, "last_reset": int(time.time())} # Safe default
    if user.get("premium") and user["premium_expiry"] < int(time.time()):
        await users_col.update_one({"user_id": user_id}, {"$set": {"premium": False}})
        user["premium"] = False
    return user

async def check_limit_only(user_id, amount):
    """Sirf check karega, limit abhi nahi badhayega"""
    user = await get_user(user_id)
    if user.get("premium"):
        return True, 0
    
    current_time = int(time.time())
    if current_time - user.get("last_reset", 0) > 86400:
        await users_col.update_one({"user_id": user_id}, {"$set": {"daily_usage": 0, "last_reset": current_time}})
        user["daily_usage"] = 0

    if user.get("daily_usage", 0) + amount > Config.FREE_DAILY_LIMIT:
        return False, Config.FREE_DAILY_LIMIT - user.get("daily_usage", 0)
    return True, Config.FREE_DAILY_LIMIT - (user.get("daily_usage", 0) + amount)

async def increment_usage(user_id, amount=1):
    """Sirf successful download ke baad call hoga"""
    user = await get_user(user_id)
    if not user.get("premium"):
        await users_col.update_one({"user_id": user_id}, {"$inc": {"daily_usage": amount}})

async def set_premium(user_id, days):
    user_id = int(user_id)
    expiry = int(time.time()) + (days * 86400)
    await users_col.update_one({"user_id": user_id}, {"$set": {"premium": True, "premium_expiry": expiry}}, upsert=True)

# ... (set_user_session, get_user_session, remove_user_session, get_setting, set_setting, remove_setting) same rahenge ...
