
"""
OpsPilot - Agent Loop

A simulated agent that:
1. Decides which tool to use.
2. Executes the tool.
3. Observes the result.
4. Produces a final response.
"""

from src.tools.executor import execute_tool


# Maximum number of tool calls allowed in one run
MAX_STEPS = 5


def run_agent(user_request: str) -> dict:
    """
    Run the simulated OpsPilot agent.

    Args:
        user_request: Incident or task provided by the user.

    Returns:
        Agent state containing observations and final response.
    """

    # Store information collected during the agent's execution
    state = {
        "user_request": user_request,
        "observations": [],
        "final_answer": None
    }

    # SIMULATED DECISION:
    # Later, an LLM will dynamically decide which tools to call.
    plan = [
        {
            "tool": "check_service_health",
            "arguments": {
                "service_name": "payment-api"
            }
        }
    ]

    print("\n[OpsPilot] Starting incident investigation...")

    # Agent execution loop
    step = 0

    while step < MAX_STEPS:

        # Stop if there are no more planned actions
        if step >= len(plan):
            print("\n[OpsPilot] No more tool calls required.")
            break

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

        # Stop if the tool execution failed
        if not result["success"]:
            print("\n[OpsPilot] Investigation stopped due to tool failure.")
            break

        step += 1

    # 4. FINAL RESPONSE
    if state["observations"] and state["observations"][-1]["success"]:

        health_result = state["observations"][-1]["result"]

        state["final_answer"] = (
            f"Incident investigation completed.\n"
            f"Service: {health_result['service']}\n"
            f"Health Status: {health_result['status']}\n"
            f"Note: This is a simulated investigation."
        )

    else:
        state["final_answer"] = (
            "The investigation could not be completed successfully."
        )

    return state


if __name__ == "__main__":

    incident = (
        "Investigate the payment-api service "
        "and check its health."
    )

    result = run_agent(incident)

    print("\n FINAL REPORT ")
    print(result["final_answer"])
