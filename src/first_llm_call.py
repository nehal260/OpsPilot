
# OpsPilot - First LLM Integration

from src.llm_client import client


# True = Simulated response
# False = Actual OpenAI API request
DEMO_MODE = True


# Incident information
incident = """
Service: payment-api
Error: Database connection timeout
Environment: Development
"""


# Instructions for the AI
instructions = """
You are OpsPilot, a DevOps incident analysis assistant.
Identify likely causes and suggest safe, read-only
troubleshooting steps. Never claim certainty without evidence.
"""


def run_demo():
    """Return a simulated AI incident analysis."""

    print("\n[DEMO MODE] No API request was made.")

    return """
INCIDENT ANALYSIS


Service: payment-api

1. What the error means:
The payment API could not establish a database
connection within the allowed time.

2. Possible root causes:
- Database server is unavailable.
- Network connectivity issues.
- Database connection pool is exhausted.

3. Safe troubleshooting steps:
- Check database service health.
- Inspect application connection logs.
- Review database connection pool metrics.

Note: This is a simulated response, not an actual
LLM-generated diagnosis.
"""


def run_live():
    """Send the incident to the actual OpenAI API."""

    response = client.responses.create(
        model="gpt-6.2-astra",
        instructions=instructions,
        input=incident,
        max_output_tokens=350,
    )

    return response.output_text


if __name__ == "__main__":

    print("\n OpsPilot ")

    if DEMO_MODE:
        result = run_demo()
    else:
        result = run_live()

    print(result)
