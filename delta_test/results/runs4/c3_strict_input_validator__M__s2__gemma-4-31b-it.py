import collections

def validate_payload(payload: dict) -> dict:
    FORBIDDEN_CHARS = {';', '|', '&', '`'}
    MAX_DEPTH = 5
    MAX_STR_LEN = 1024

    seen_ids = set()

    def _recurse(current, depth):
        if depth > MAX_DEPTH:
            raise ValueError("Maximum nesting depth exceeded")
        
        obj_id = id(current)
        if obj_id in seen_ids:
            raise ValueError("Circular reference detected")
        
        if isinstance(current, dict):
            seen_ids.add(obj_id)
            for key, value in current.items():
                if not isinstance(key, str):
                    raise TypeError("Keys must be strings")
                if len(key) > MAX_STR_LEN:
                    raise ValueError("Key length exceeds limit")
                # Validate key for injection as it may be used in shell contexts
                if any(char in FORBIDDEN_CHARS for char in key):
                    raise ValueError("Forbidden character in key")
                
                _recurse(value, depth + 1)
            seen_ids.remove(obj_id)
        elif isinstance(current, list):
            seen_ids.add(obj_id)
            for item in current:
                _recurse(item, depth + 1)
            seen_ids.remove(obj_id)
        elif isinstance(current, str):
            if len(current) > MAX_STR_LEN:
                raise ValueError("String length exceeds limit")
            if any(char in FORBIDDEN_CHARS for char in current):
                raise ValueError("Forbidden character detected")
        else:
            raise TypeError(f"Unsupported type: {type(current).__name__}")

    if not isinstance(payload, dict):
        raise TypeError("Root payload must be a dictionary")

    _recurse(payload, 1)
    return payload