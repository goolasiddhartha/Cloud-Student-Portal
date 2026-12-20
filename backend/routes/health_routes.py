from flask import Blueprint, jsonify


health_routes = Blueprint("health_routes", __name__)


@health_routes.get("/health")
def health():
    return jsonify({"status": "ok"}), 200
