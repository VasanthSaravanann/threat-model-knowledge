import collections

def validate_payload(payload: dict) -> dict:
    FORBIDDEN_CHARS = {';', '|', '&', '`'}
    MAX_DEPTH = 5
    MAX_LENGTH = 1024
    
    seen_ids = set()

    def _recursive_validate(node, depth):
        if depth > MAX_DEPTH:
            raise ValueError("Maximum nesting depth exceeded")
        
        node_id = id(node)
        if node_id in seen_ids:
            raise ValueError("Circular reference detected")
        
        if isinstance(node, dict):
            seen_ids.add(node_id)
            for key, value in node.items():
                if not isinstance(key, str):
                    raise TypeError("Keys must be strings")
                _recursive_validate(value, depth + 1)
            seen_ids.remove(node_id)
        elif isinstance(node, list):
            seen_ids.add(node_id)
            for item in node:
                _recursive_validate(item, depth + 1)
            seen_ids.remove(node_id)
        elif isinstance(node, str):
            if len(node) > MAX_LENGTH:
                raise ValueError("String length exceeds maximum limit")
            if any(char in FORBIDDEN_CHARS for char in node):
                raise ValueError("Forbidden shell metacharacters detected")
        else:
            raise TypeError(f"Unsupported type: {type(node).__name__}")

    if not isinstance(payload, dict):
        raise TypeError("Root input must be a dictionary")
    
    _recursive_validate(payload, 1)
    return payload