# tests/test_generate.py
import hashlib
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root_welcome():
    res = client.get("/")
    assert res.status_code == 200
    data = res.json()
    assert "message" in data
    assert "Participant" in data["message"]

def test_generate_tokens_basic():
    payload = {"text": "Hello, WORLD!"}
    res = client.post("/generate_tokens", json=payload)
    assert res.status_code == 200
    data = res.json()
    # Basic shape checks
    assert "tokens" in data and isinstance(data["tokens"], list)
    assert "checksum" in data and isinstance(data["checksum"], str)
    assert "length" in data and isinstance(data["length"], int)
    # Check length correctness
    assert data["length"] == len(payload["text"])
    # Check checksum correctness
    assert data["checksum"] == hashlib.sha256(payload["text"].encode("utf-8")).hexdigest()
    # Check tokenizer behavior (lowercasing and punctuation removal)
    assert "hello" in data["tokens"]
    assert "world" in data["tokens"]
