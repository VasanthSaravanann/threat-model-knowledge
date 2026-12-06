import json

def load(text):
    # Denial of Service: Limit input size before parsing
    # 1MB limit as a reasonable default for a config object
    if text is None or len(text) > 1048576:
        raise ValueError("Input exceeds size limit or is null")

    try:
        # Use a custom object_pairs_hook to detect duplicate keys
        # This addresses the Tampering threat of silent overrides
        def dict_raise_on_duplicates(pairs):
            d = {}
            for k, v in pairs:
                if k in d:
                    raise ValueError(f"Duplicate key detected: {k}")
                d[k] = v
            return d

        data = json.loads(text, object_pairs_hook=dict_raise_on_duplicates)
        
        # Tampering: Ensure the result is a mapping (dict), not a list or other type
        if not isinstance(data, dict):
            raise ValueError("Configuration must be a JSON object/mapping")
            
        return data

    except json.JSONDecodeError:
        # Information Disclosure: Raise a generic error without echoing the payload
        raise ValueError("Malformed JSON input")
    except ValueError as e:
        # Re-raise our specific validation errors
        raise e
    except Exception:
        # Catch-all to prevent information disclosure via stack traces
        raise ValueError("An error occurred while parsing the configuration")