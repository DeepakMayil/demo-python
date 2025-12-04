# models.py
from pydantic import BaseModel

class GenerateRequest(BaseModel):
    """
    Request model for POST /generate_tokens
    JSON body example:
    { "text": "some string" }
    """
    text: str
