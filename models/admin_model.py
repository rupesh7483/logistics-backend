from utils.db import mongo

def admin_collection():
    return mongo.db.admins
