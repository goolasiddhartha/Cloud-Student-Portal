import re
import sqlite3

from backend.database import get_db


EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class DuplicateRegistrationError(Exception):
    """Raised when a registration number is already present."""


def validate_student(data):
    """Return cleaned student fields, or an explanatory validation error."""
    if not isinstance(data, dict):
        return None, "Provide student details as a JSON object."

    fields = {}
    for key in ("name", "reg_no", "email", "course"):
        value = data.get(key)
        if not isinstance(value, str) or not value.strip():
            return None, "All fields (name, reg_no, email and course) are required."
        fields[key] = value.strip()

    if len(fields["name"]) > 100:
        return None, "Student name must be 100 characters or fewer."
    if len(fields["reg_no"]) > 50:
        return None, "Registration number must be 50 characters or fewer."
    if len(fields["email"]) > 254 or not EMAIL_PATTERN.fullmatch(fields["email"]):
        return None, "Enter a valid email address."
    if len(fields["course"]) > 100:
        return None, "Course must be 100 characters or fewer."
    return fields, None


def list_students():
    rows = get_db().execute(
        "SELECT id, name, reg_no, email, course FROM students ORDER BY id"
    ).fetchall()
    return [dict(row) for row in rows]


def create_student(fields):
    """Save validated fields with a parameterized query and return the new row."""
    connection = get_db()
    try:
        cursor = connection.execute(
            """
            INSERT INTO students (name, reg_no, email, course)
            VALUES (?, ?, ?, ?)
            """,
            (fields["name"], fields["reg_no"], fields["email"], fields["course"]),
        )
        connection.commit()
    except sqlite3.IntegrityError as error:
        connection.rollback()
        if "students.reg_no" in str(error):
            raise DuplicateRegistrationError from error
        raise

    return {
        "id": cursor.lastrowid,
        "name": fields["name"],
        "reg_no": fields["reg_no"],
        "email": fields["email"],
        "course": fields["course"],
    }
