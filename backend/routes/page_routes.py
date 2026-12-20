import os

from flask import Blueprint, send_from_directory


page_routes = Blueprint("page_routes", __name__)
FRONTEND_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "frontend")
)


def send_page(filename):
    return send_from_directory(FRONTEND_DIR, filename)


@page_routes.get("/")
def home_page():
    return send_page("index.html")


@page_routes.get("/register")
def register_page():
    return send_page("register.html")


@page_routes.get("/students")
def students_page():
    return send_page("students.html")


@page_routes.get("/calculator")
def calculator_page():
    return send_page("calculator.html")


@page_routes.get("/api")
def api_page():
    return send_page("api.html")
