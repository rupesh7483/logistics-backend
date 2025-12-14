from flask import Blueprint, request
from controllers.shipment_controller import create_shipment, get_shipment, update_shipment
from flask_jwt_extended import jwt_required

shipment_bp = Blueprint("shipment", __name__)

@shipment_bp.route("/create", methods=["POST"])
@jwt_required()
def create():
    return create_shipment(request.json)

@shipment_bp.route("/<tracking_id>", methods=["GET"])
def get(tracking_id):
    return get_shipment(tracking_id)
@shipment_bp.route("/update/<tracking_id>", methods=["PUT"])
@jwt_required()
def update(tracking_id):
    return update_shipment(tracking_id, request.json)


