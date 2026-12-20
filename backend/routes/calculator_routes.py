from flask import Blueprint, jsonify, request

from backend.services.calculator_service import calculate


calculator_routes = Blueprint("calculator_routes", __name__)


@calculator_routes.route("/api/calculate", methods=["POST"])
def calculate_api():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Send a JSON object with a, b and operation."}), 400

    result, error = calculate(
        payload.get("a"), payload.get("b"), payload.get("operation")
    )
    if error:
        return jsonify({"error": error}), 400
    return jsonify({"result": result}), 200
