
"""
OpsPilot - Agent-Level Automated Tests

Tests the complete multi-tool agent workflow.
"""

from src.agent import run_agent


def test_agent_successful_investigation():
    """Verify that the agent completes an investigation."""

    result = run_agent(
        "Investigate payment-api"
    )

    assert result["status"] == "completed"
    assert len(result["observations"]) == 2
    assert result["final_answer"] is not None


def test_agent_uses_both_tools():
    """Verify that both investigation tools execute."""

    result = run_agent(
        "Investigate payment-api"
    )

    executed_tools = [
        observation["tool"]
        for observation in result["observations"]
    ]

    assert "check_service_health" in executed_tools
    assert "search_application_logs" in executed_tools


def test_agent_report_contains_evidence():
    """Verify that the final report includes investigation evidence."""

    result = run_agent(
        "Investigate payment-api"
    )

    assert "payment-api" in result["final_answer"]
    assert "healthy" in result["final_answer"]
    assert "Database connection timeout" in result["final_answer"]


def test_agent_handles_tool_failure(monkeypatch):
    """
    Verify that the agent handles a failed tool
    and preserves earlier successful observations.
    """

    from src import agent

    original_executor = agent.execute_tool

    def simulated_executor(tool_name, arguments):

        if tool_name == "search_application_logs":
            return {
                "tool": tool_name,
                "success": False,
                "error": "Simulated log search failure"
            }

        return original_executor(tool_name, arguments)

    # Temporarily replace the executor
    monkeypatch.setattr(
        agent,
        "execute_tool",
        simulated_executor
    )

    result = run_agent(
        "Investigate payment-api"
    )

    assert result["status"] == "incomplete"
    assert len(result["observations"]) == 2

    # First tool succeeded
    assert result["observations"][0]["success"] is True

    # Second tool failed
    assert result["observations"][1]["success"] is False

    # Earlier evidence must remain available
    assert "PARTIAL INVESTIGATION REPORT" in result["final_answer"]


def test_agent_handles_first_tool_failure(monkeypatch):
    """Verify behaviour when the first tool fails."""

    from src import agent

    def simulated_executor(tool_name, arguments):
        return {
            "tool": tool_name,
            "success": False,
            "error": "Simulated health check failure"
        }

    monkeypatch.setattr(
        agent,
        "execute_tool",
        simulated_executor
    )

    result = run_agent(
        "Investigate payment-api"
    )

    assert result["status"] == "incomplete"
    assert len(result["observations"]) == 1
    assert result["observations"][0]["success"] is False
    assert "INVESTIGATION FAILED" in result["final_answer"]
