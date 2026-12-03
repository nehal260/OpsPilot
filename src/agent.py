
"""
OpsPilot - Multi-Tool Agent Loop

The simulated agent:
1. Checks service health.
2. Searches application logs.
3. Collects observations.
4. Generates an incident report.
"""

from src.tools.executor import execute_tool


MAX_STEPS = 5


def run_agent(user_request: str) -> dict:
    """
    Run a simulated multi-tool incident investigation.
    """

    # Agent's working memory for this execution
    state = {
        "user_request": user_request,
        "observations": [],
        "final_answer": None
    }

    # Predefined investigation plan.
    # Later, an LLM will generate these decisions dynamically.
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

    # Agent execution loop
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

        # Stop if a tool fails
        if not result["success"]:
            print("\n[OpsPilot] Investigation stopped due to tool failure.")
            break

        step += 1

    # 4. FINAL RESPONSE
    if len(state["observations"]) == 2 and all(
        observation["success"]
        for observation in state["observations"]
    ):

        health_result = state["observations"][0]["result"]
        log_result = state["observations"][1]["result"]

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
            "pressure may be contributing to the incident.\n\n"
            "Note: This is a simulated investigation. "
            "The assessment is not an LLM-generated diagnosis."
        )

    else:
        state["final_answer"] = (
            "Investigation could not be completed successfully. "
            "Review the tool execution results."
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
