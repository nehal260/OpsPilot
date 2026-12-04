
"""
OpsPilot - Tool Schemas

Describes available tools so an LLM
can understand how to request their execution.
"""

TOOL_SCHEMAS = [

    # Tool 1: Check service health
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
    },

    # Tool 2: Search application logs
    {
        "name": "search_application_logs",

        "description": (
            "Search application logs for a specific service. "
            "Optionally filter the results using a keyword."
        ),

        "parameters": {
            "type": "object",

            "properties": {

                "service_name": {
                    "type": "string",
                    "description": (
                        "Name of the application service "
                        "whose logs need to be searched."
                    )
                },

                "keyword": {
                    "type": "string",
                    "description": (
                        "Optional keyword to filter log messages. "
                        "For example, 'database' or 'timeout'. "
                        "If omitted, all logs for the service are returned."
                    )
                }
            },

            "required": ["service_name"]
        }
    }

]
