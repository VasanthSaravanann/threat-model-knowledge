import json

def load(text):
    """
    Parses the text as JSON and returns the mapping it contains.
    Raises ValueError on malformed input or if the result is not a mapping.
    """
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, TypeError) as e:
        raise ValueError(f"Malformed JSON input: {e}") from e

    if not isinstance(data, dict):
        raise ValueError("Configuration must be a JSON object (mapping).")

    return data