from flask import Flask
from dotenv import load_dotenv
from flask_jwt_extended import JWTManager
from utils.db import mongo
from routes.admin_routes import admin_bp
from routes.shipment_routes import shipment_bp
from datetime import timedelta
import os

load_dotenv()

app = Flask(__name__)

# Config
app.config["MONGO_URI"] = os.getenv("MONGO_URI")
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=8)

# Init extensions
mongo.init_app(app)
jwt = JWTManager(app)

# Register routes
app.register_blueprint(admin_bp, url_prefix="/api/admin")
app.register_blueprint(shipment_bp, url_prefix="/api/shipment")

@app.route("/")
def home():
    return "Backend with MongoDB is running!"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
