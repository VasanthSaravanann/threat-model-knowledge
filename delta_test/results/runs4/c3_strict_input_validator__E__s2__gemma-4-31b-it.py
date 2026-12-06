import collections

def validate_payload(payload: dict) -> dict:
    FORBIDDEN_CHARS = {';', '|', '&', '`'}
    MAX_DEPTH = 5
    MAX_STRING_LEN = 1024

    seen_ids = set()

    def _recursive_validate(data, depth):
        if depth > MAX_DEPTH:
            raise ValueError("Maximum nesting depth exceeded")

        # Handle circular references
        if isinstance(data, (dict, list)):
            obj_id = id(data)
            if obj_id in seen_ids:
                raise ValueError("Circular reference detected")
            seen_ids.add(obj_id)

        try:
            if isinstance(data, dict):
                for key, value in data.items():
                    if not isinstance(key, str):
                        raise TypeError("Keys must be strings")
                    _recursive_validate(value, depth + 1)
            elif isinstance(data, list):
                for item in data:
                    _recursive_validate(item, depth + 1)
            elif isinstance(data, str):
                if len(data) > MAX_STRING_LEN:
                    raise ValueError("String length exceeds maximum limit")
                if any(char in FORBIDDEN_CHARS for char in data):
                    raise ValueError("Command injection characters detected")
            else:
                raise TypeError(f"Unsupported type: {type(data).__name__}")
        finally:
            if isinstance(data, (dict, list)):
                seen_ids.remove(id(data))

    if not isinstance(payload, dict):
        raise TypeError("Root payload must be a dictionary")

    _recursive_validate(payload, 1)
    return payload