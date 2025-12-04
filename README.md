# Token Generator FastAPI App

## Overview
This small FastAPI app exposes two routes:
- `GET /` : welcome message.
- `POST /generate_tokens` : accepts JSON `{ "text": "..." }` and returns:
  - `tokens`: list of tokens (strings)
  - `checksum`: SHA256 checksum of the `text`
  - `length`: character length of the `text`

## Run in Codespaces (Linux) / Unix
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install fastapi uvicorn pytest httpx
uvicorn main:app --reload --port 8000
