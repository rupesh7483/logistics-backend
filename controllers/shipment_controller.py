from models.shipment_model import shipment_collection
from datetime import datetime

def create_shipment(data):
    if shipment_collection().find_one({"trackingId": data["trackingId"]}):
        return {"msg": "Tracking ID already exists"}, 400

    shipment_collection().insert_one({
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
    })

    return {"msg": "Shipment created successfully"}, 201


def get_shipment(tracking_id):
    shipment = shipment_collection().find_one(
        {"trackingId": tracking_id},
        {"_id": 0}
    )

    if not shipment:
        return {"msg": "Shipment not found"}, 404

    return shipment, 200
def update_shipment(tracking_id, data):
    shipment = shipment_collection().find_one({"trackingId": tracking_id})

    if not shipment:
        return {"msg": "Shipment not found"}, 404

    shipment_collection().update_one(
        {"trackingId": tracking_id},
        {
            "$set": {
                "currentStatus": data["status"]
            },
            "$push": {
                "history": {
                    "status": data["status"],
                    "location": data.get("location"),
                    "timestamp": datetime.utcnow()
                }
            }
        }
    )

    return {"msg": "Shipment updated successfully"}, 200
