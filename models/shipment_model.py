from utils.db import mongo
from datetime import datetime

def shipment_collection():
    return mongo.db.shipments

def create_shipment(data):
    shipment = {
        "trackingId": data["trackingId"],
        "senderName": data["senderName"],
        "receiverName": data["receiverName"],
        "origin": data["origin"],
        "destination": data["destination"],
        "currentStatus": data["currentStatus"],
        "history": [
            {
                "status": data["currentStatus"],
                "location": data.get("origin"),
                "timestamp": datetime.utcnow()
            }
        ],
        "createdAt": datetime.utcnow()
    }
    shipment_collection().insert_one(shipment)
    return shipment
