import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://jsonplaceholder.typicode.com/"
TOKEN = os.getenv("TOKEN")
HEADER = {
    "Authorization" : f"Bearer {TOKEN}",
    "Content-Type" : "application/json"
}

