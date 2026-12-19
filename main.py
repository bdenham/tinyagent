import os

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError, OpenAI


def main() -> None:
    load_dotenv()

    model = os.getenv("OLLAMA_MODEL", "gemma4:e4b")
    client = OpenAI(
        base_url="http://localhost:11434/v1/",
        api_key="ollama",
        timeout=120.0,
        max_retries=0,
    )

    try:
        result = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Hi! How's life?"}],
        )
    except APIConnectionError as error:
        raise SystemExit("Cannot reach Ollama. Start it with 'ollama serve'.") from error
    except APIStatusError as error:
        raise SystemExit(
            f"Ollama returned HTTP {error.status_code}: {error.message}\n"
            f"Check that the model is installed with 'ollama pull {model}'."
        ) from error

    print(result.choices[0].model_dump_json(indent=2))


if __name__ == "__main__":
    main()
