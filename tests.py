from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class HealthCheckTests(APITestCase):
    def test_health_check_returns_ok(self):
        url = reverse("health-check")
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["status"], "ok")
        self.assertEqual(response.data["database"], "ok")

    def test_health_check_is_publicly_accessible(self):
        """The probe must work without authentication or it can't be polled by infra."""
        url = reverse("health-check")
        response = self.client.get(url)

        self.assertNotEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
