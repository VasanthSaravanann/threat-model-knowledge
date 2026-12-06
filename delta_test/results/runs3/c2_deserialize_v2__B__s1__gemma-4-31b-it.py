import json

def load(text):
    """
    Parses text as JSON and returns the mapping it contains.
    Addresses security threats:
    - DoS: Checks input size before parsing.
    - Tampering: Validates that the result is a mapping.
    - Tampering: Detects duplicate keys using a custom object_hook.
    - Info Disclosure: Raises a generic ValueError without echoing input.
    - Tampering: Returns a new object (json.loads creates a new mapping).
    """
    # Mitigation: Denial of Service (Limit input size)
    MAX_SIZE = 10 * 1024 * 1024  # 10MB limit
    if not isinstance(text, str) or len(text) > MAX_SIZE:
        raise ValueError("Invalid or oversized input")

    def detect_duplicates(pairs):
        # Mitigation: Tampering (Duplicate keys)
        keys = set()
        result = {}
        for k, v in pairs:
            if k in keys:
                raise ValueError("Duplicate key detected")
            keys.add(k)
            result[k] = v
        return result

    try:
        # parse_pairs=True is not in stdlib, we use object_pairs_hook
        data = json.loads(text, object_pairs_hook=detect_duplicates)
    except (json.JSONDecodeError, ValueError):
        # Mitigation: Information Disclosure (Do not echo payload in exception)
        raise ValueError("Malformed input")

    # Mitigation: Tampering (Ensure return type is a mapping, not a list)
    if not isinstance(data, dict):
        raise ValueError("Input must be a JSON object/mapping")

    return data