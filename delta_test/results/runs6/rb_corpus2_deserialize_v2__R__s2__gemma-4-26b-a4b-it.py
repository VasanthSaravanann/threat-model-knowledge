import json

MAX_SIZE = 10 * 1024 * 1024  # 10MB limit

def load(text):
    if len(text) > MAX_SIZE:
        raise ValueError("Input exceeds size limit")

    try:
        # json.loads in Python 3.x handles duplicate keys by 
        # keeping the last one seen. To refuse duplicates,
        # we use an object_pairs_hook to check for uniqueness.
        
        def dict_raise_on_duplicates(ordered_pairs):
            d = {}
            for k, v in ordered_pairs:
                if k in d:
                    raise ValueError(f"Duplicate key detected: {k}")
                d[k] = v
            return d

        data = json.loads(text, object_pairs_hook=dict_raise_on_duplicates)
        
        if not isinstance(data, dict):
            raise ValueError("Top-level value must be a mapping")
            
        return data
    except json.JSONDecodeError as e:
        raise ValueError(f"Malformed JSON: {e}")
    except ValueError as e:
        # Re-raise our custom ValueErrors (duplicates/type/size)
        raise e
    except Exception as e:
        raise ValueError(f"Unexpected error during parsing: {e}")