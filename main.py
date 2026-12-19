"""Send a message to a local Ollama model and display its response.

Start Ollama with `ollama serve`, then run this file with `python main.py`.
"""

import os

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError, OpenAI


def main():
    # 1. Read settings from .env. Use gemma4:e4b if no model is configured.
    load_dotenv()
    model_name = os.getenv("OLLAMA_MODEL", "gemma4:e4b")

    # 2. Set up a connection to Ollama on this computer.
    # Ollama supports the OpenAI client library; no OpenAI account is needed.
    ollama = OpenAI(
        base_url="http://localhost:11434/v1/",
        api_key="ollama",  # The library requires a value; Ollama ignores it.
        timeout=120.0,  # Allow up to two minutes for a response.
        max_retries=0,  # Report a failed request without retrying it.
    )

    # 3. Change this text to ask the model a different question.
    user_message = "Hi! How are you?"

    # 4. Send the message. The "user" role means it comes from us.
    # If the request fails, stop with an explanation of what to check.
    try:
        response = ollama.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": user_message}],
        )
    except APIConnectionError as error:
        raise SystemExit("Cannot reach Ollama. Start it with 'ollama serve'.") from error
    except APIStatusError as error:
        raise SystemExit(
            f"Ollama returned HTTP {error.status_code}: {error.message}\n"
            f"Check that the model is installed with 'ollama pull {model_name}'."
        ) from error

    # 5. Display the first answer as formatted JSON (structured text).
    # Python counts from zero, so [0] selects the first answer.
    print(response.choices[0].message.content)


# Run main() when this file is started with `python main.py`.
if __name__ == "__main__":
    main()
