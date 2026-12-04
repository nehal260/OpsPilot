
"""
OpsPilot - Tool Schemas

Describes available tools so an LLM
can understand how to request their execution.
"""

TOOL_SCHEMAS = [

    {
        "name": "check_service_health",

        "description": (
            "Check whether a given application service "
            "is healthy, unhealthy, or unknown."
        ),

        "parameters": {
            "type": "object",

            "properties": {
                "service_name": {
                    "type": "string",
                    "description": (
                        "Name of the application service "
                        "whose health needs to be checked."
                    )
                }
            },

            "required": ["service_name"]
        }
    }

]
