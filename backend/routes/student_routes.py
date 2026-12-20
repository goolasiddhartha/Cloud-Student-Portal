from flask import Blueprint, jsonify, request

from backend.services.student_service import (
    DuplicateRegistrationError,
    create_student,
    list_students,
    validate_student,
)


student_routes = Blueprint("student_routes", __name__)


@student_routes.route("/api/students", methods=["GET", "POST"])
def students_api():
    if request.method == "GET":
        return jsonify(list_students()), 200

    fields, error = validate_student(request.get_json(silent=True))
    if error:
        return jsonify({"error": error}), 400
    try:
        student = create_student(fields)
    except DuplicateRegistrationError:
        return jsonify({"error": "That registration number is already in use."}), 409
    return jsonify(student), 201
