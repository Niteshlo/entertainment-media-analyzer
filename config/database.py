from pymongo import MongoClient
from dotenv import load_dotenv
import os
import certifi

load_dotenv()

DB_NAME = os.getenv("DB_NAME", "entertainment_db")

def connect():
    client = MongoClient(
        "mongodb+srv://nitesh:Nitesh%401234@cluster0.a3evapy.mongodb.net/",
        serverSelectionTimeoutMS=60000,
        connectTimeoutMS=60000,
        socketTimeoutMS=60000,
        tlsCAFile=certifi.where()
    )
    return client[DB_NAME]

def get_collection(name):
    return connect()[name]

if __name__ == "__main__":
    try:
        db = connect()
        db.command("ping")
        print(f"*** Connected to MongoDB: {db.name} ***")
    except Exception as e:
        print(f"*** Connection Failed: {e} ***")