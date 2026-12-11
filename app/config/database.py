import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DATABASE_NAME = os.getenv("DATABASE_NAME")

client = MongoClient(MONGO_URI)

db = client[DATABASE_NAME]

categories_collection = db["categories"]
products_collection = db["products"]

try:
    client.admin.command("ping")
    print("¡Conexión exitosa con MongoDB Atlas!")
except Exception as e:
    print("Error al conectar con MongoDB:", e)