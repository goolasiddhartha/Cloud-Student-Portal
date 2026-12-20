import os
import tempfile
import unittest

from backend.app import create_app


class CalculatorApiTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.app = create_app(
            {
                "TESTING": True,
                "DATABASE_PATH": os.path.join(self.temp_dir.name, "students.db"),
                "SECRET_KEY": "test-key",
            }
        )
        self.client = self.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_supported_operations(self):
        cases = [
            ("add", 12, 4, 16),
            ("subtract", 12, 4, 8),
            ("multiply", 12, 4, 48),
            ("divide", 12, 4, 3),
        ]
        for operation, a, b, expected in cases:
            with self.subTest(operation=operation):
                response = self.client.post(
                    "/api/calculate",
                    json={"a": a, "b": b, "operation": operation},
                )
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.json, {"result": expected})

    def test_invalid_values_and_division_by_zero_return_bad_request(self):
        cases = [
            {"a": 1, "b": 0, "operation": "divide"},
            {"a": "not-a-number", "b": 2, "operation": "add"},
            {"a": 1, "b": 2, "operation": "power"},
            {"a": 1, "b": 2, "operation": []},
            {"a": float("inf"), "b": 2, "operation": "add"},
        ]
        for payload in cases:
            with self.subTest(payload=payload):
                response = self.client.post("/api/calculate", json=payload)
                self.assertEqual(response.status_code, 400)
                self.assertIn("error", response.json)

    def test_non_object_json_returns_bad_request(self):
        response = self.client.post("/api/calculate", json=[12, 4, "multiply"])
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
