import os

from dotenv import load_dotenv
from openai import OpenAI


def main() -> None:
    load_dotenv()

    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("Add your OPENAI_API_KEY to .env before running this program.")

    client = OpenAI()
    print("Environment is ready and the OpenAI client was initialized.")


if __name__ == "__main__":
    main()
