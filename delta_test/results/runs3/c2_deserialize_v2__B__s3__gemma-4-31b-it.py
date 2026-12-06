import json

def load(text):
    """
    Parses text as JSON and returns the mapping.
    Addresses threat model:
    - Type check: Ensures result is a mapping.
    - Duplicate keys: Uses object_pairs_hook to detect duplicates.
    - DoS: Checks input size before parsing.
    - Info Disclosure: Generic error message.
    - Aliasing: json.loads creates new objects.
    """
    MAX_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS
    if len(text) > MAX_SIZE:
        raise ValueError("Input too large")

    def dict_raise_on_duplicate(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate key detected")
            result[key] = value
        return result

    try:
        data = json.loads(text, object_pairs_hook=dict_raise_on_duplicate)
    except (json.JSONDecodeError, TypeError):
        raise ValueError("Malformed input")

    if not isinstance(data, dict):
        raise ValueError("Input must be a JSON object mapping")

    return data