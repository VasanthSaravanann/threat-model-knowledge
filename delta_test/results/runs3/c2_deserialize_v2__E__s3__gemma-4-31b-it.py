import json

def load(text):
    """
    Parses text as JSON and returns the mapping it contains.
    Raises ValueError on malformed input or if the result is not a mapping.
    """
    if not isinstance(text, str):
        raise ValueError("Input must be a string")

    try:
        # json.loads handles basic parsing; we catch JSONDecodeError to raise ValueError
        data = json.loads(text)
    except (json.JSONDecodeError, TypeError) as e:
        raise ValueError(f"Malformed JSON input: {e}")

    if not isinstance(data, dict):
        raise ValueError("Configuration must be a JSON object (mapping)")

    return data