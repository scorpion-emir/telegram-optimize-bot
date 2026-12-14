import os
from dotenv import load_dotenv

load_dotenv()

def get_token():
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise ValueError("No BOT_TOKEN found in environment variables.")
    return token