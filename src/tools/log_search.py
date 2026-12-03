
"""
OpsPilot - Application Log Search Tool

Searches simulated application logs
for a particular service and keyword.
"""


# Simulated application logs
APPLICATION_LOGS = [
    {
        "service": "payment-api",
        "level": "ERROR",
        "message": "Database connection timeout after 30 seconds"
    },
    {
        "service": "payment-api",
        "level": "WARNING",
        "message": "Database connection pool usage reached 90%"
    },
    {
        "service": "payment-api",
        "level": "INFO",
        "message": "Payment service started successfully"
    },
    {
        "service": "user-api",
        "level": "ERROR",
        "message": "Authentication service unavailable"
    },
    {
        "service": "notification-api",
        "level": "INFO",
        "message": "Notification sent successfully"
    }
]


def search_application_logs(
    service_name: str,
    keyword: str = ""
) -> dict:
    """
    Search application logs by service and optional keyword.

    Args:
        service_name: Name of the application service.
        keyword: Optional text to search for in log messages.

    Returns:
        Dictionary containing matching logs and their count.
    """

    matching_logs = []

    for log in APPLICATION_LOGS:

        # Match the requested service
        if log["service"] != service_name:
            continue

        # Match the keyword if one was provided
        if keyword and keyword.lower() not in log["message"].lower():
            continue

        matching_logs.append(log)

    return {
        "service": service_name,
        "keyword": keyword,
        "total_matches": len(matching_logs),
        "logs": matching_logs
    }


if __name__ == "__main__":

    print(" OpsPilot Log Search ")

    result = search_application_logs(
        service_name="payment-api",
        keyword="database"
    )

    print(result)
