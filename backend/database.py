import os
import sqlite3

from flask import current_app, g


def get_db():
    """Return the request-scoped SQLite connection."""
    if "db" not in g:
        connection = sqlite3.connect(current_app.config["DATABASE_PATH"], timeout=10)
        connection.row_factory = sqlite3.Row
        g.db = connection
    return g.db


def close_db(_error=None):
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


def init_db(app):
    """Create the database and students table before the app serves requests."""
    database_path = app.config["DATABASE_PATH"]
    os.makedirs(os.path.dirname(os.path.abspath(database_path)), exist_ok=True)
    with sqlite3.connect(database_path, timeout=10) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                reg_no TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL,
                course TEXT NOT NULL
            )
            """
        )
