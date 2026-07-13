from pymongo import MongoClient
from app.config import MONGO_URI, DATABASE_NAME

# Create MongoDB client
client = MongoClient(MONGO_URI)

# Select database
db = client[DATABASE_NAME]

# Collections
users_collection = db["users"]
cards_collection = db["cards"]
transactions_collection = db["transactions"]
fraud_collection = db["fraud_labels"]