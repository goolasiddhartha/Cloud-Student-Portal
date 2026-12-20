import os


BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))


class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY", "local-development-key-change-in-production"
    )
    DATABASE_PATH = os.environ.get(
        "DATABASE_PATH", os.path.join(BACKEND_DIR, "data", "students.db")
    )
