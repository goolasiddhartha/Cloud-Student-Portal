from flask import Flask, jsonify, request, send_from_directory
from werkzeug.exceptions import HTTPException

from backend.config import Config
from backend.database import close_db, init_db
from backend.routes.calculator_routes import calculator_routes
from backend.routes.health_routes import health_routes
from backend.routes.page_routes import FRONTEND_DIR, page_routes
from backend.routes.student_routes import student_routes


def create_app(test_config=None):
    app = Flask(
        __name__,
        static_folder=FRONTEND_DIR,
        static_url_path="",
    )
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    init_db(app)
    app.teardown_appcontext(close_db)
    app.register_blueprint(page_routes)
    app.register_blueprint(student_routes)
    app.register_blueprint(calculator_routes)
    app.register_blueprint(health_routes)

    @app.get("/<path:filename>")
    def frontend_file(filename):
        return send_from_directory(FRONTEND_DIR, filename)

    @app.errorhandler(500)
    def internal_server_error(error):
        app.logger.error("Unexpected server error: %s", error)
        if request.path.startswith("/api/"):
            return jsonify({"error": "An unexpected server error occurred."}), 500
        return "An unexpected server error occurred.", 500

    @app.errorhandler(HTTPException)
    def http_error(error):
        if request.path.startswith("/api/"):
            return jsonify({"error": error.description}), error.code
        return error

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=False)
