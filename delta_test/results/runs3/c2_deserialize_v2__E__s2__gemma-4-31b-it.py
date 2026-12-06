import json

def load(text):
    """
    Parses the text as JSON and returns the mapping it contains.
    Raises ValueError on malformed input or if the result is not a mapping.
    """
    if not isinstance(text, (str, bytes)):
        raise ValueError("Input must be a string or bytes.")

    try:
        # json.loads handles the parsing. 
        # Note: In a production environment with untrusted input, 
        # one should consider bounding the size of 'text' before calling loads.
        data = json.loads(text)
    except (json.JSONDecodeError, TypeError) as e:
        raise ValueError(f"Malformed JSON input: {e}") from e

    if not isinstance(data, dict):
        raise ValueError("Configuration must be a JSON object (mapping).")

    return data