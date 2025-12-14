from flask import Blueprint, request
from controllers.admin_controller import register_admin, login_admin

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/register", methods=["POST"])
def register():
    return register_admin(request.json)

@admin_bp.route("/login", methods=["POST"])
def login():
    return login_admin(request.json)
