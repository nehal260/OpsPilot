
"""
OpsPilot - Tool Executor

Validates and executes tools registered
in the OpsPilot Tool Registry.
"""

from typing import Any
from inspect import signature

from src.tools.registry import get_tool


def execute_tool(
    tool_name: str,
    arguments: dict[str, Any]
) -> dict[str, Any]:
    """
    Execute a registered tool with validated arguments.

    Args:
        tool_name: Name of the registered tool.
        arguments: Arguments required by the tool.

    Returns:
        Dictionary containing execution status and result.
    """

    try:

        # 1. Validate the arguments container
        if not isinstance(arguments, dict):
            raise TypeError("Tool arguments must be a dictionary.")

        # 2. Retrieve the requested tool
        tool_function = get_tool(tool_name)

        # 3. Validate arguments against the function signature
        signature(tool_function).bind(**arguments)

        # 4. Execute the tool
        result = tool_function(**arguments)

        # 5. Return successful execution result
        return {
            "tool": tool_name,
            "success": True,
            "result": result
        }

    except Exception as error:

        # Return a structured error instead of crashing the agent
        return {
            "tool": tool_name,
            "success": False,
            "error": str(error)
        }


if __name__ == "__main__":

    print(" OpsPilot Tool Executor ")

    # Test 1: Valid tool execution
    result = execute_tool(
        "check_service_health",
        {"service_name": "payment-api"}
    )

    print("\nTest 1 - Valid execution:")
    print(result)

    # Test 2: Unknown tool
    result = execute_tool(
        "unknown_tool",
        {}
    )

    print("\nTest 2 - Unknown tool:")
    print(result)

    # Test 3: Missing required argument
    result = execute_tool(
        "check_service_health",
        {}
    )

    print("\nTest 3 - Missing argument:")
    print(result)
