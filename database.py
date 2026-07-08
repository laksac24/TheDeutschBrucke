from pymongo import MongoClient
import os
from dotenv import load_dotenv
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)
db = client["German"]

demo_collection = db["demo-users"]
user_collection = db["users"]
slot_collection = db["slots"]