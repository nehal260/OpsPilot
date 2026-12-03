
"""
OpsPilot - Service Health Check Tool

This module provides a simulated health-check
function for application services.
"""


def check_service_health(service_name: str) -> dict:
    """
    Check the health status of a given service.

    Args:
        service_name: Name of the application service.

    Returns:
        Dictionary containing service name and status.
    """

    # Simulated service health information
    services = {
        "payment-api": "healthy",
        "user-api": "unhealthy",
        "notification-api": "healthy"
    }

    # Retrieve service status
    status = services.get(service_name, "unknown")

    return {
        "service": service_name,
        "status": status
    }


if __name__ == "__main__":

    result = check_service_health("payment-api")

    print(result)
