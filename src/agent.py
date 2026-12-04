
"""
OpsPilot - Multi-Tool Agent with Failure Handling

The agent:
1. Executes multiple investigation tools.
2. Collects observations.
3. Tracks execution status.
4. Generates a report based on available evidence.
"""

from src.tools.executor import execute_tool


MAX_STEPS = 5


def run_agent(user_request: str) -> dict:
    """Run a simulated incident investigation."""

    state = {
        "user_request": user_request,
        "observations": [],
        "final_answer": None,
        "status": "in_progress"
    }

    # Predefined plan: later replaced by LLM decisions
    plan = [
        {
            "tool": "check_service_health",
            "arguments": {
                "service_name": "payment-api"
            }
        },
        {
            "tool": "search_application_logs",
            "arguments": {
                "service_name": "payment-api",
                "keyword": "database"
            }
        }
    ]

    print("\n[OpsPilot] Starting incident investigation...")

    step = 0

    while step < MAX_STEPS and step < len(plan):

        # 1. DECISION
        action = plan[step]

        tool_name = action["tool"]
        arguments = action["arguments"]

        print(f"\n[Step {step + 1}] Decision: Call {tool_name}")

        # 2. ACTION
        result = execute_tool(tool_name, arguments)

        print(f"[Step {step + 1}] Tool executed.")

        # 3. OBSERVATION
        state["observations"].append(result)

        print(f"[Step {step + 1}] Observation: {result}")

        # Stop safely when a tool fails
        if not result["success"]:
            state["status"] = "incomplete"
            print("\n[OpsPilot] Investigation stopped due to tool failure.")
            break

        step += 1

    # 4. DETERMINE FINAL STATUS
    if state["status"] == "in_progress":

        if step == len(plan):
            state["status"] = "completed"
        else:
            state["status"] = "incomplete"

    # 5. GENERATE FINAL REPORT
    successful_observations = [
        observation
        for observation in state["observations"]
        if observation["success"]
    ]

    if len(successful_observations) == 2:

        health_result = successful_observations[0]["result"]
        log_result = successful_observations[1]["result"]

        matching_logs = log_result["logs"]

        if matching_logs:
            log_summary = "\n".join(
                f"- [{log['level']}] {log['message']}"
                for log in matching_logs
            )
        else:
            log_summary = "No matching application logs found."

        state["final_answer"] = (
            "INCIDENT INVESTIGATION REPORT\n"
            f"Service: {health_result['service']}\n"
            f"Health Status: {health_result['status']}\n"
            f"Matching Log Entries: {log_result['total_matches']}\n\n"
            "Relevant Application Logs:\n"
            f"{log_summary}\n\n"
            "Preliminary Assessment:\n"
            "Database connectivity or connection pool "
            "pressure may be contributing to the incident."
        )

    elif successful_observations:

        state["final_answer"] = (
            "PARTIAL INVESTIGATION REPORT\n"
            "Some investigation steps succeeded, but the "
            "investigation could not be completed.\n"
            f"Successful tool calls: {len(successful_observations)}"
        )

    else:

        state["final_answer"] = (
            "INVESTIGATION FAILED\n"
            "No investigation tools completed successfully."
        )

    state["final_answer"] += (
        f"\n\nInvestigation Status: {state['status'].upper()}"
        "\nNote: This is a simulated investigation."
    )

    return state


if __name__ == "__main__":

    incident = (
        "Investigate payment-api because users "
        "are experiencing payment failures."
    )

    result = run_agent(incident)

    print("\n FINAL REPORT ")
    print(result["final_answer"])
