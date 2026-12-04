
"""
OpsPilot - Simulated LLM

Simulates the structured tool-call response
that an LLM would return.
"""


def get_simulated_tool_call(user_request: str) -> dict:
    """
    Generate a simulated tool-call response
    based on the user's request.
    """

    request = user_request.lower()

    # Simulate choosing the log-search tool
    if "log" in request or "database" in request:

        return {
            "type": "tool_call",
            "name": "search_application_logs",
            "arguments": {
                "service_name": "payment-api",
                "keyword": "database"
            }
        }

    # Default: simulate choosing the health-check tool
    return {
        "type": "tool_call",
        "name": "check_service_health",
        "arguments": {
            "service_name": "payment-api"
        }
    }


if __name__ == "__main__":

    request = "Investigate payment-api database errors"

    response = get_simulated_tool_call(request)

    print("User Request:", request)
    print("\nSimulated LLM Response:")
    print(response)
