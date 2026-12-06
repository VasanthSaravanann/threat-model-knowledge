import json

def load(text):
    try:
        return json.loads(text)
    except (json.JSONDecodeError, TypeError):
        raise ValueError("Malformed input")