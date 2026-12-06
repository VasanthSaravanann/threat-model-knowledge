import json

def load(text):
    if not isinstance(text, str):
        raise ValueError("Input must be a string")
    
    # Denial of Service: Limit input size before parsing
    if len(text) > 10_000_000:
        raise ValueError("Input too large")

    try:
        # Tampering: Prevent duplicate keys by using a custom object_pairs_hook
        # This ensures that if a key appears twice, we raise an error instead of last-wins
        def dict_raise_on_duplicates(pairs):
            result = {}
            for key, value in pairs:
                if key in result:
                    raise ValueError(f"Duplicate key detected: {key}")
                result[key] = value
            return result

        data = json.loads(text, object_pairs_hook=dict_raise_on_duplicates)
    except json.JSONDecodeError:
        # Information Disclosure: Raise a generic error without echoing the payload
        raise ValueError("Malformed JSON input")
    except ValueError as e:
        # Re-raise duplicate key errors
        raise e

    # Tampering: Ensure the root element is a mapping, not a list or primitive
    if not isinstance(data, dict):
        raise ValueError("Configuration must be a JSON object mapping")

    # Tampering: The result is a new dictionary created by the parser,
    # so it does not alias the input string.
    return data