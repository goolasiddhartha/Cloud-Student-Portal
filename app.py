"""Compatibility entry point; production uses backend.app:app."""

from backend.app import app


if __name__ == "__main__":
    app.run(debug=False)
