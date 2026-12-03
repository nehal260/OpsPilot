from openai import OpenAI

from src.config import get_openai_api_key


# Initialize the OpenAI client
client = OpenAI(
    api_key=get_openai_api_key()
)
