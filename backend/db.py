from pymongo import MongoClient

MONGO_URL = "mongodb://localhost:27017/"

client = MongoClient(MONGO_URL)
db = client["svg_database"]        # database name
svg_collection = db["svg_files"]   # collection name
