
"""
OpsPilot - Tool Call Handler Tests
"""

from src.tool_call_handler import handle_tool_call


def test_handler_executes_log_search():
    """Verify that the handler executes the selected log tool."""

    result = handle_tool_call(
        "Investigate payment-api database errors"
    )

    assert result["success"] is True
    assert result["tool"] == "search_application_logs"
    assert result["result"]["total_matches"] == 2


def test_handler_executes_health_check():
    """Verify that the handler executes the health-check tool."""

    result = handle_tool_call(
        "Check payment-api health"
    )

    assert result["success"] is True
    assert result["tool"] == "check_service_health"
    assert result["result"]["status"] == "healthy"
