import json

SIZE_LIMIT = 10 * 1024 * 1024  # Example 10MB limit

def load(text):
    if len(text) > SIZE_LIMIT:
        raise ValueError("Input exceeds size limit")

    try:
        # Use object_pairs_hook to detect duplicate keys during parsing
        def reject_duplicates(pairs):
            result = {}
            for key, value in pairs:
                if key in result:
                    raise ValueError(f"Duplicate key: {key}")
                result[key] = value
            return result

        data = json.loads(text, object_pairs_hook=reject_duplicates)
    except json.JSONDecodeError as e:
        raise ValueError(f"Malformed JSON: {e}")

    if not isinstance(data, dict):
        raise ValueError("Top-level value must be a mapping")

    return data