import json

MAX_SIZE = 1024 * 1024  # 1MB limit

def load(text):
    if len(text) > MAX_SIZE:
        raise ValueError("Input exceeds size limit")

    try:
        # json.loads does not detect duplicate keys by default.
        # We use object_pairs_hook to validate uniqueness during parsing.
        def dict_raise_on_duplicates(ordered_pairs):
            d = {}
            for k, v in ordered_pairs:
                if k in d:
                    raise ValueError(f"Duplicate key: {k}")
                d[k] = v
            return d

        data = json.loads(text, object_pairs_hook=dict_raise_on_duplicates)
    except (json.JSONDecodeError, ValueError) as e:
        raise ValueError(str(e))

    if not isinstance(data, dict):
        raise ValueError("Top-level value must be a mapping")

    return data