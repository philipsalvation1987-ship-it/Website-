from django.db import connection
from django.utils import timezone
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView


class HealthCheckView(APIView):
    """
    Lightweight liveness/readiness probe.

    Returns 200 with the API and database status. Used by Docker
    healthchecks, load balancers, and uptime monitors — intentionally
    unauthenticated so infrastructure can poll it without credentials.
    """

    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request):
        database_status = "ok"
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
        except Exception:  # noqa: BLE001 — deliberately broad: any DB failure means "down"
            database_status = "unavailable"

        overall_status = "ok" if database_status == "ok" else "degraded"

        return Response(
            {
                "status": overall_status,
                "service": "nova-trust-bank-api",
                "database": database_status,
                "timestamp": timezone.now().isoformat(),
            },
            status=200 if overall_status == "ok" else 503,
        )
