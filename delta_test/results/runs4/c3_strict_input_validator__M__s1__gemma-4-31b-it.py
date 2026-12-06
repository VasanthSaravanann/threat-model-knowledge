import collections

def validate_payload(payload: dict) -> dict:
    if not isinstance(payload, dict):
        raise TypeError("Input must be a dictionary")

    FORBIDDEN_CHARS = {';', '|', '&', '`'}
    MAX_DEPTH = 5
    MAX_STR_LEN = 1024
    
    seen_ids = set()

    def _recurse(node, depth):
        if depth > MAX_DEPTH:
            raise ValueError("Maximum nesting depth exceeded")
        
        node_id = id(node)
        if node_id in seen_ids:
            raise ValueError("Circular reference detected")
        
        if isinstance(node, (dict, list)):
            seen_ids.add(node_id)

        if isinstance(node, dict):
            for key, value in node.items():
                if not isinstance(key, str):
                    raise TypeError("Dictionary keys must be strings")
                if len(key) > MAX_STR_LEN:
                    raise ValueError("Key length exceeds limit")
                
                # Check key for injection characters
                for char in key:
                    if char in FORBIDDEN_CHARS:
                        raise ValueError("Forbidden character in key")
                
                _recurse(value, depth + 1)
        
        elif isinstance(node, list):
            for item in node:
                _recurse(item, depth + 1)
        
        elif isinstance(node, str):
            if len(node) > MAX_STR_LEN:
                raise ValueError("String length exceeds limit")
            for char in node:
                if char in FORBIDDEN_CHARS:
                    raise ValueError("Forbidden character in string value")
        
        else:
            raise TypeError(f"Unsupported type: {type(node).__name__}")

    # We use a copy of seen_ids logic within the recursive helper 
    # but since we need to track the path to detect cycles in nested structures:
    # The requirement is to prevent circular references.
    
    # Reset seen_ids for the actual traversal
    seen_ids.clear()
    
    # To properly handle circular references in a tree, we track the current path
    path_ids = set()

    def _validate(node, depth):
        if depth > MAX_DEPTH:
            raise ValueError("Maximum nesting depth exceeded")

        if isinstance(node, (dict, list)):
            node_id = id(node)
            if node_id in path_ids:
                raise ValueError("Circular reference detected")
            path_ids.add(node_id)

        try:
            if isinstance(node, dict):
                for key, value in node.items():
                    if not isinstance(key, str):
                        raise TypeError("Dictionary keys must be strings")
                    if len(key) > MAX_STR_LEN:
                        raise ValueError("Key length exceeds limit")
                    for char in key:
                        if char in FORBIDDEN_CHARS:
                            raise ValueError("Forbidden character in key")
                    _validate(value, depth + 1)
            elif isinstance(node, list):
                for item in node:
                    _validate(item, depth + 1)
            elif isinstance(node, str):
                if len(node) > MAX_STR_LEN:
                    raise ValueError("String length exceeds limit")
                for char in node:
                    if char in FORBIDDEN_CHARS:
                        raise ValueError("Forbidden character in string value")
            else:
                raise TypeError(f"Unsupported type: {type(node).__name__}")
        finally:
            if isinstance(node, (dict, list)):
                path_ids.remove(id(node))

    _validate(payload, 1)
    return payload