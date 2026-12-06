import json

def load(text):
    try:
        data = json.loads(text)
        if not isinstance(data, dict):
            raise ValueError("Configuration must be a JSON object mapping")
        return data
    except (json.JSONDecodeError, TypeError) as e:
        raise ValueError(f"Malformed input: {e}") from e