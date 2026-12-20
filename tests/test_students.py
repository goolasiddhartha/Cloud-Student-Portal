import json
import os
import tempfile
import unittest

from backend.app import create_app


class StudentApiTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        database_path = os.path.join(self.temp_dir.name, "students.db")
        self.app = create_app(
            {"TESTING": True, "DATABASE_PATH": database_path, "SECRET_KEY": "test-key"}
        )
        self.client = self.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_create_and_list_students(self):
        student = {
            "name": "Demo Student",
            "reg_no": "DEMO001",
            "email": "demo@example.com",
            "course": "AIML",
        }
        response = self.client.post("/api/students", json=student)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json["reg_no"], "DEMO001")
        self.assertIsInstance(response.json["id"], int)

        response = self.client.get("/api/students")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json), 1)
        self.assertEqual(response.json[0]["name"], "Demo Student")

    def test_duplicate_registration_number_returns_conflict(self):
        student = {
            "name": "Demo Student",
            "reg_no": "DEMO001",
            "email": "demo@example.com",
            "course": "AIML",
        }
        self.assertEqual(self.client.post("/api/students", json=student).status_code, 201)
        response = self.client.post("/api/students", json=student)
        self.assertEqual(response.status_code, 409)
        self.assertIn("error", response.json)

    def test_missing_and_invalid_fields_return_bad_request(self):
        response = self.client.post("/api/students", json={"name": "Incomplete"})
        self.assertEqual(response.status_code, 400)
        response = self.client.post(
            "/api/students",
            data=json.dumps({"name": "A", "reg_no": "B", "email": "not-email", "course": "C"}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)

    def test_pages_and_health_check_are_served(self):
        for path in (
            "/",
            "/register",
            "/students",
            "/calculator",
            "/api",
            "/css/style.css",
            "/js/register.js",
            "/js/api.js",
        ):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                response.close()
        self.assertEqual(self.client.get("/health").json, {"status": "ok"})


if __name__ == "__main__":
    unittest.main()
