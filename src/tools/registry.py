
"""
OpsPilot - Tool Registry

Maintains a central collection of tools
available to the agent.
"""

from typing import Callable, Any

from src.tools.health_check import check_service_health
from src.tools.log_search import search_application_logs


# Stores tool names and their corresponding Python functions
TOOL_REGISTRY: dict[str, Callable[..., Any]] = {}


def register_tool(tool_name: str, tool_function: Callable[..., Any]) -> None:
    """
    Register a Python function as an available tool.
    """

    if tool_name in TOOL_REGISTRY:
        raise ValueError(f"Tool '{tool_name}' is already registered.")

    TOOL_REGISTRY[tool_name] = tool_function


def get_tool(tool_name: str) -> Callable[..., Any]:
    """
    Retrieve a tool function using its name.
    """

    if tool_name not in TOOL_REGISTRY:
        raise KeyError(f"Tool '{tool_name}' is not registered.")

    return TOOL_REGISTRY[tool_name]


def list_tools() -> list[str]:
    """
    Return the names of all registered tools.
    """

    return list(TOOL_REGISTRY.keys())


# Register available OpsPilot tools
register_tool("check_service_health", check_service_health)
register_tool("search_application_logs", search_application_logs)


if __name__ == "__main__":

    print(" OpsPilot Tool Registry ")

    print("\nAvailable tools:")
    for tool_name in list_tools():
        print(f"- {tool_name}")

    print("\nTesting tool retrieval:")

    health_tool = get_tool("check_service_health")

    result = health_tool("payment-api")

    print(result)
