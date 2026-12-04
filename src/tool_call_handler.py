
"""
OpsPilot - Tool Call Handler

Receives a simulated LLM tool-call request
and passes it to the existing tool executor.
"""

from src.simulated_llm import get_simulated_tool_call
from src.tools.executor import execute_tool


def handle_tool_call(user_request: str) -> dict:
    """
    Generate a simulated tool call and execute it.
    """

    # 1. Get the simulated LLM response
    tool_call = get_simulated_tool_call(user_request)

    print("\n[OpsPilot] Tool request received:")
    print(tool_call)

    # 2. Check whether the response is a tool call
    if tool_call.get("type") != "tool_call":
        return {
            "success": False,
            "error": "Invalid tool-call type."
        }

    # 3. Extract tool name and arguments
    tool_name = tool_call["name"]
    arguments = tool_call["arguments"]

    # 4. Execute through the existing executor
    result = execute_tool(tool_name, arguments)

    print("\n[OpsPilot] Tool execution result:")
    print(result)

    return result


if __name__ == "__main__":

    request = "Investigate payment-api database errors"

    print(" OpsPilot Tool Call Handler ")

    result = handle_tool_call(request)

    print("\n Final Execution Status ")
    print("Success:", result["success"])
