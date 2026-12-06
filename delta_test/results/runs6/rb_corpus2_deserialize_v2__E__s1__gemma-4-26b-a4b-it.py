import json

def load(text):
    """
    Parses the input text as JSON and returns the mapping.
    Raises ValueError if the input is malformed or not a dictionary.
    """
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, TypeError) as e:
        raise ValueError(f"Malformed JSON input: {e}")

    if not isinstance(data, dict):
        raise ValueError("Input must be a JSON object (mapping).")

    return data