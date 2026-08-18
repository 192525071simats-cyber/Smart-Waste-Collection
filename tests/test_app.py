import unittest
from app import app


class SmartWasteTestCase(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_health(self):
        response = self.client.get("/api/health")
        self.assertEqual(response.status_code, 200)

    def test_stats(self):
        response = self.client.get("/api/stats")
        self.assertEqual(response.status_code, 200)

    def test_bins(self):
        response = self.client.get("/api/bins")
        self.assertEqual(response.status_code, 200)

    def test_predictions(self):
        response = self.client.get("/api/predictions")
        self.assertEqual(response.status_code, 200)

    def test_routes(self):
        response = self.client.get("/api/routes")
        self.assertEqual(response.status_code, 200)

    def test_notifications(self):
        response = self.client.get("/api/notifications")
        self.assertEqual(response.status_code, 200)

    def test_analytics(self):
        response = self.client.get("/api/analytics")
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()