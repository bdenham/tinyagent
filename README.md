# tinyagent

Python starter for the book's agent examples, using Ollama for local inference.

## Install and start Ollama

```bash
brew install ollama
ollama serve
```

Leave the server running. Its OpenAI-compatible API is at
`http://localhost:11434/v1/`.

## Download the models

In another terminal, run:

```bash
ollama pull gemma4:e4b
ollama pull gemma3:12b
```

Plan for GB-sized downloads. The 12B model needs more memory to run than the
smaller model.

## Run the example

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

If `.venv` already exists at the current project location, skip its creation.
Recreate it after moving the project rather than copying an old environment.

The script sends a user message to `gemma4:e4b` and prints the first response
choice as JSON. Ollama handles the model's prompt template and needs no real
OpenAI API key. The inference request goes to your local server.

To use the other model:

```bash
OLLAMA_MODEL=gemma3:12b python main.py
```

You can also set `OLLAMA_MODEL` in `.env`. The `.gitignore` file excludes `.env`;
never commit it.
