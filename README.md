# tinyagent

Starter Python environment for following the book's agent examples.

## Activate the environment

```bash
source .venv/bin/activate
```

## Configure the API key

Open `.env` and set:

```dotenv
OPENAI_API_KEY=your_real_key_here
```

Never commit `.env`; it is excluded by `.gitignore`.

## Run the starter check

```bash
python main.py
```

The script only checks that the key is present and initializes the client. It does not make an API request.
