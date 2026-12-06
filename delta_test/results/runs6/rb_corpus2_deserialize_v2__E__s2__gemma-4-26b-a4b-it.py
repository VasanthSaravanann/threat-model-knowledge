import json

def load(text):
    try:
        return json.loads(text)
    except (json.JSONDecodeError, TypeError) as e:
        raise ValueError(f"Malformed configuration: {e}") from e