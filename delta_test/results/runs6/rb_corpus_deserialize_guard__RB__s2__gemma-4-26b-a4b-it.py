import json
import sys

MAX_INPUT_SIZE = 1_000_000  # 1MB limit
MAX_DEPTH = 100

def _validate_structure(data, depth):
    if depth > MAX_DEPTH:
        raise ValueError("Exceeded maximum JSON nesting depth")
    
    if isinstance(data, dict):
        for key, value in data.items():
            if not isinstance(key, str):
                raise ValueError("JSON keys must be strings")
            _validate_structure(value, depth + 1)
    elif isinstance(data, list):
        for item in data:
            _validate_structure(item, depth + 1)
    elif isinstance(data, (str, int, float, bool, type(None))):
        return
    else:
        raise ValueError(f"Unexpected data type encountered: {type(data).__name__}")

def parse_config(text):
    if not isinstance(text, str):
        raise ValueError("Input must be a string")
    
    if len(text) > MAX_INPUT_SIZE:
        raise ValueError("Input text exceeds maximum allowed size")

    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON syntax: {e}")

    if not isinstance(data, dict):
        raise ValueError("Parsed JSON is not a dictionary object")

    _validate_structure(data, 0)
    
    return data