
"""
OpsPilot - Automated Tool Tests

Tests health checking, log searching,
and tool execution.
"""

from src.tools.health_check import check_service_health
from src.tools.log_search import search_application_logs
from src.tools.executor import execute_tool


def test_health_check():
    """Verify that the health-check tool works."""

    result = check_service_health("payment-api")

    assert result["service"] == "payment-api"
    assert result["status"] == "healthy"


def test_log_search():
    """Verify that log search finds database logs."""

    result = search_application_logs(
        service_name="payment-api",
        keyword="database"
    )

    assert result["total_matches"] 
    assert len(result["logs"]) 


def test_unknown_service():
    """Verify behaviour for an unknown service."""

    result = check_service_health("unknown-api")

    assert result["status"] == "unknown"


def test_tool_executor():
    """Verify that the executor runs registered tools."""

    result = execute_tool(
        "check_service_health",
        {"service_name": "payment-api"}
    )

    assert result["success"] is True
    assert result["result"]["status"] == "healthy"


def test_unknown_tool():
    """Verify that unknown tools return structured errors."""

    result = execute_tool(
        "unknown_tool",
        {}
    )

    assert result["success"] is False
    assert "error" in result


def test_health_check_tool_schema():
    """Verify that the health-check tool schema is correctly defined."""

    from src.tools.schemas import TOOL_SCHEMAS

    schema = TOOL_SCHEMAS[0]

    assert schema["name"] == "check_service_health"
    assert "description" in schema

    parameters = schema["parameters"]

    assert parameters["type"] == "object"
    assert parameters["properties"]["service_name"]["type"] == "string"
    assert "service_name" in parameters["required"]


def test_log_search_tool_schema():
    """Verify the log-search tool schema."""

    from src.tools.schemas import TOOL_SCHEMAS

    schema = TOOL_SCHEMAS[1]

    assert schema["name"] == "search_application_logs"

    parameters = schema["parameters"]

    assert parameters["type"] == "object"

    assert parameters["properties"]["service_name"]["type"] == "string"
    assert parameters["properties"]["keyword"]["type"] == "string"

    assert "service_name" in parameters["required"]
    assert "keyword" not in parameters["required"]
