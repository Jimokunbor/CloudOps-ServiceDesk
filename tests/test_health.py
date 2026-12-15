# CloudOps ServiceDesk - Automated Health API Tests

from datetime import datetime
from unittest.mock import patch

from app.api.health import health_check


# Verify the health endpoint response independently
# of external background processing services.
def test_health_check_response():

    with patch("app.api.health.send_notification.delay"):

        response = health_check()

        assert response["status"] == "healthy"
        assert response["application"] == "CloudOps ServiceDesk"
        assert response["version"] == "1.0.0"
        assert response["environment"] == "development"


# Verify that the health response contains a valid UTC timestamp.
def test_health_check_timestamp():

    with patch("app.api.health.send_notification.delay"):

        response = health_check()

        timestamp = datetime.fromisoformat(response["timestamp"])

        assert timestamp.tzinfo is not None
        assert timestamp.utcoffset().total_seconds() == 0


# Verify that the health endpoint dispatches
# the expected background notification.
def test_health_check_notification():

    with patch(
        "app.api.health.send_notification.delay"
    ) as mock_notification:

        health_check()

        mock_notification.assert_called_once_with(
            "Health endpoint checked successfully."
        )