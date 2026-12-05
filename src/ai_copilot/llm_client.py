
import os

from dotenv import load_dotenv
from openai import OpenAI


# Load configuration from the root .env file
load_dotenv()


def chat(messages, temperature=0.5, max_tokens=512, stream=False):
    """Send messages to the configured LLM."""

    api_key = os.getenv("LLM_API_KEY")
    base_url = os.getenv("LLM_BASE_URL")
    model = os.getenv("LLM_MODEL")

    if not api_key or api_key == "your_nvidia_api_key_here":
        raise ValueError("Set LLM_API_KEY in the .env file.")

    if not base_url or not model:
        raise ValueError("Check LLM_BASE_URL and LLM_MODEL.")

    client = OpenAI(
        api_key=api_key,
        base_url=base_url,
        timeout=60.0,
        max_retries=2,
    )

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        stream=stream,
        extra_body={
        "chat_template_kwargs": {
            "enable_thinking": False
        }
      }
    )

    return response
