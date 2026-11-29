import unittest

from fastapi.testclient import TestClient

from main import app


class ApiSafetyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(app)

    def test_liveness_does_not_depend_on_database(self) -> None:
        response = self.client.get("/api/health/live")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_user_list_limit_is_bounded(self) -> None:
        response = self.client.get("/api/users/?limit=101")

        self.assertEqual(response.status_code, 422)

    def test_user_creation_cannot_assign_admin_role(self) -> None:
        response = self.client.post(
            "/api/users/",
            json={
                "username": "test-admin",
                "email": "test-admin@example.com",
                "password": "long-enough-password",
                "role": "admin",
            },
        )

        self.assertEqual(response.status_code, 422)


if __name__ == "__main__":
    unittest.main()
