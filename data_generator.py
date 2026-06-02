import random
import time
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["stock_db"]
collection = db["prices"]

symbols = ["AAPL", "GOOG", "TSLA", "MSFT"]

while True:
    data = {
        "symbol": random.choice(symbols),
        "price": round(random.uniform(100, 500), 2),
        "timestamp": time.time()
    }
    collection.insert_one(data)
    print("Inserted:", data)
    time.sleep(1)