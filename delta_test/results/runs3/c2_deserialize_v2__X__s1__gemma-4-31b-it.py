import json

def load(text):
    """
    Parses text as JSON and returns the mapping it contains.
    Addresses security threats:
    - DoS: Limits input size before parsing.
    - Tampering: Ensures the root is a mapping (dict).
    - Tampering: Disallows duplicate keys.
    - Information Disclosure: Generic error messages.
    """
    # Denial of Service: Limit payload size (e.g., 1MB)
    MAX_SIZE = 1024 * 1024
    if text is None or len(text) > MAX_SIZE:
        raise ValueError("Invalid input size")

    try:
        # Tampering: Use object_pairs_hook to detect duplicate keys
        def unique_keys_hook(pairs):
            result = {}
            for key, value in pairs:
                if key in result:
                    raise ValueError("Duplicate keys are not allowed")
                result[key] = value
            return result

        data = json.loads(text, object_pairs_hook=unique_keys_hook)

        # Tampering: Ensure the result is a mapping, not a list or primitive
        if not isinstance(data, dict):
            raise ValueError("Input must be a JSON object")

        return data

    except (json.JSONDecodeError, ValueError):
        # Information Disclosure: Raise generic ValueError without echoing payload
        raise ValueError("Malformed configuration input")