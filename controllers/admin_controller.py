from models.admin_model import admin_collection
from utils.auth import hash_password, check_password
from flask_jwt_extended import create_access_token

def register_admin(data):
    if admin_collection().find_one({"username": data["username"]}):
        return {"msg": "Admin already exists"}, 400

    admin_collection().insert_one({
        "username": data["username"],
        "password": hash_password(data["password"])
    })

    return {"msg": "Admin registered successfully"}, 201


def login_admin(data):
    admin = admin_collection().find_one({"username": data["username"]})

    if not admin:
        return {"msg": "Invalid credentials"}, 401

    if not check_password(data["password"], admin["password"]):
        return {"msg": "Invalid credentials"}, 401

    token = create_access_token(identity=admin["username"])
    return {"access_token": token}, 200
