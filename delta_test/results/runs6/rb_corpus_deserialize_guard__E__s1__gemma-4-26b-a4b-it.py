import json

def parse_config(text):
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, TypeError):
        raise ValueError("Invalid JSON format")

    if not isinstance(data, dict):
        raise ValueError("Parsed JSON is not a configuration object")

    return data