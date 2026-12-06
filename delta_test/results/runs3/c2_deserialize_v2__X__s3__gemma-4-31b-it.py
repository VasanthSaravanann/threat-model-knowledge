import json

def load(text):
    # DoS: Limit input size before parsing
    MAX_SIZE = 10 * 1024 * 1024  # 10MB
    if not isinstance(text, str):
        raise ValueError("Input must be a string")
    if len(text) > MAX_SIZE:
        raise ValueError("Input exceeds maximum allowed size")

    try:
        # Tampering: Use object_pairs_hook to detect duplicate keys
        def dict_raise_on_duplicates(pairs):
            d = {}
            for k, v in pairs:
                if k in d:
                    raise ValueError(f"Duplicate key detected: {k}")
                d[k] = v
            return d

        data = json.loads(text, object_pairs_hook=dict_raise_on_duplicates)
        
        # Tampering: Ensure the root is a mapping, not a list or scalar
        if not isinstance(data, dict):
            raise ValueError("Configuration must be a JSON object (mapping)")
            
        return data

    except json.JSONDecodeError:
        # Information disclosure: Raise generic error without echoing payload
        raise ValueError("Malformed JSON input")
    except ValueError as e:
        # Re-raise specific validation errors
        raise e
    except Exception:
        # Catch-all for unexpected parsing issues
        raise ValueError("An error occurred while parsing the configuration")