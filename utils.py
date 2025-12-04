# utils.py
"""
Utility functions for token generation.

The project expects a generate(text: str) -> list[str] function to exist.
We provide a simple, clear implementation here so you can 'explore' it.
"""
from typing import List
import re

def generate(text: str) -> List[str]:
    """
    Simple tokenizer:
    - Lowercases the text
    - Splits on whitespace and punctuation
    - Removes empty tokens
    """
    if not isinstance(text, str):
        raise TypeError("generate() expects a string")

    # split by any sequence of non-word characters (keeps words and numbers)
    tokens = re.split(r"\W+", text.lower())
    # remove empty tokens
    return [t for t in tokens if t]
