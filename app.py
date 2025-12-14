from routes.shipment_routes import shipment_bp
from routes.admin_routes import admin_bp
from flask import Flask
from dotenv import load_dotenv
from flask_jwt_extended import JWTManager
from utils.db import mongo
import os

load_dotenv()

app = Flask(__name__)

app.config["MONGO_URI"] = os.getenv("MONGO_URI")
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")

mongo.init_app(app)
jwt = JWTManager(app)
app.register_blueprint(admin_bp, url_prefix="/api/admin")
app.register_blueprint(shipment_bp, url_prefix="/api/shipment")



@app.route("/")
def home():
    return "Backend with MongoDB is running!"

if __name__ == "__main__":
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
