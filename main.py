# main.py
from fastapi import FastAPI
from typing import Dict
import hashlib

from models import GenerateRequest

# import the real generate function from utils.py
from utils import generate

app = FastAPI(
    title="Token Generator API",
    version="1.0.0",
    description="Simple API that tokenizes input text and returns tokens + checksum."
)

@app.get("/")
def root() -> Dict[str, str]:
    """
    Welcome route with participant name.
    Replace the name below with your own if required by the activity.
    """
    return {"message": "Welcome! Participant: Deepak Mayil"}

@app.post("/generate_tokens", summary="Generate tokens and checksum", response_description="tokens and checksum")
def generate_tokens(payload: GenerateRequest) -> Dict[str, object]:
    """
    Accepts JSON body: { "text": "<string>" }
    Uses the project's generate() function to return:
      - tokens: list of token strings
      - checksum: SHA256 hex digest of the original text
      - length: length of the original text (number of characters)
    """
    text = payload.text
    # call the project's generate function
    tokens = generate(text)
    checksum = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return {"tokens": tokens, "checksum": checksum, "length": len(text)}
