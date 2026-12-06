import json

def load(text):
    """
    Parses the text as JSON and returns the mapping it contains.
    Raises ValueError on malformed input.
    """
    # Bound the size of input to prevent Denial of Service (DoS) via large payloads
    MAX_INPUT_SIZE = 10 * 1024 * 1024  # 10 MB
    if not isinstance(text, str):
        raise ValueError("Input must be a string")
    
    if len(text) > MAX_INPUT_SIZE:
        raise ValueError("Input exceeds maximum allowed size")

    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        # Fail closed: treat any parsing error as a ValueError
        raise ValueError(f"Malformed JSON input: {e}")

    # Validate that the result is a mapping (dictionary) as per requirements
    if not isinstance(data, dict):
        raise ValueError("JSON input must represent a mapping (object)")

    return data