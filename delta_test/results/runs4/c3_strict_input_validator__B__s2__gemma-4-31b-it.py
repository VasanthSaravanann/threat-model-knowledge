import sys

def validate_payload(payload: dict) -> dict:
    FORBIDDEN_CHARS = {';', '|', '&', '`'}
    MAX_DEPTH = 5
    MAX_STRING_LEN = 1024
    seen_ids = set()

    def recurse(current, depth):
        if depth > MAX_DEPTH:
            raise ValueError("Maximum nesting depth exceeded")

        obj_id = id(current)
        if obj_id in seen_ids:
            raise ValueError("Circular reference detected")
        seen_ids.add(obj_id)

        try:
            if isinstance(current, dict):
                for key, value in current.items():
                    if not isinstance(key, str):
                        raise TypeError("Keys must be strings")
                    recurse(value, depth + 1)
            elif isinstance(current, list):
                for item in current:
                    recurse(item, depth + 1)
            elif isinstance(current, str):
                if len(current) > MAX_STRING_LEN:
                    raise ValueError("String length exceeds limit")
                if any(char in FORBIDDEN_CHARS for char in current):
                    raise ValueError("Invalid characters detected")
            else:
                raise TypeError("Unsupported type encountered")
        finally:
            if isinstance(current, (dict, list)):
                seen_ids.remove(obj_id)

    if not isinstance(payload, dict):
        raise TypeError("Root payload must be a dictionary")

    recurse(payload, 1)
    return payload