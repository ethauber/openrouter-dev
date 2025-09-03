# OpenRouter Quickstart

Quickstart examples for OpenRouter's unified LLM API. This shows basic usage and streaming for applications that need redundancy across multiple AI providers.

## What is OpenRouter?

OpenRouter gives access to hundreds of AI models from various providers through their API. It's built for applications where redundancy and provider diversity are the core requirements. If one provider goes down then it is possible to switch to another easily.

## Repository Contents

- `main.py` - Basic API usage (non-streaming)
- `streaming_demo.py` - Real-time streaming demon
- `Pipfile` - Python dependencies

## Quick Start

1. Install: `pipenv install`
2. Set API Key: Replace the key in both Python files with yours from [OpenRouter](https://openrouter.ai/keys)
3. Run:
   ```bash
   pipenv run python main.py           # Basic usage
   pipenv run python streaming_demo.py # Streaming
   ```

## Resources
- [Quickstart Docs](https://openrouter.ai/quickstart)
- [Streaming Docs](https://openrouter.ai/docs/api-reference/streaming)
- [Models](https://openrouter.ai/models)
