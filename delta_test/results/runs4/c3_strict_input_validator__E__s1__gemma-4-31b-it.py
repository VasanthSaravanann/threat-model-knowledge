import collections

def validate_payload(payload: dict) -> dict:
    FORBIDDEN_CHARS = {';', '|', '&', '`'}
    MAX_DEPTH = 5
    MAX_STR_LEN = 1024

    seen_ids = set()

    def _recursive_validate(node, depth):
        if depth > MAX_DEPTH:
            raise ValueError("Maximum nesting depth exceeded")

        node_id = id(node)
        if node_id in seen_ids:
            raise ValueError("Circular reference detected")
        
        # Only track containers for circular references
        is_container = isinstance(node, (dict, list))
        if is_container:
            seen_ids.add(node_id)

        try:
            if isinstance(node, dict):
                for key, value in node.items():
                    if not isinstance(key, str):
                        raise TypeError("Dictionary keys must be strings")
                    _recursive_validate(value, depth + 1)
            
            elif isinstance(node, list):
                for item in node:
                    _recursive_validate(item, depth + 1)
            
            elif isinstance(node, str):
                if len(node) > MAX_STR_LEN:
                    raise ValueError("String length exceeds maximum limit")
                if any(char in FORBIDDEN_CHARS for char in node):
                    raise ValueError("Forbidden shell metacharacters detected")
            
            else:
                raise TypeError(f"Unsupported type: {type(node).__name__}")
        
        finally:
            if is_container:
                seen_ids.remove(node_id)

    if not isinstance(payload, dict):
        raise TypeError("Root payload must be a dictionary")

    _recursive_validate(payload, 1)
    return payload