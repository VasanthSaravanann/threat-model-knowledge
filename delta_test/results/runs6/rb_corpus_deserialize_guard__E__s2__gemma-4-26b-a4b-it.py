import json

def parse_config(text):
    """
    Parses a JSON string and returns the resulting dictionary.
    Raises ValueError if the parsed value is not a JSON object (dict).
    """
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, TypeError) as e:
        raise ValueError(f"Invalid JSON format: {e}")

    if not isinstance(data, dict):
        raise ValueError("Parsed JSON is not a configuration object")

    return data