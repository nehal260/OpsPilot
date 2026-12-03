
import os
from pathlib import Path

from dotenv import load_dotenv


# Find the root directory of the project
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Locate the .env file
ENV_FILE = PROJECT_ROOT / ".env"

# Load environment variables from .env
load_dotenv(dotenv_path=ENV_FILE)


def get_openai_api_key() -> str:
    """
    Retrieve the OpenAI API key securely.

    Raises:
        RuntimeError: If the API key is not configured.
    """
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is missing. "
            "Please configure it in the project's .env file."
        )

    return api_key
