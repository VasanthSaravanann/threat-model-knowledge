import collections

def validate_payload(payload: dict) -> dict:
    if not isinstance(payload, dict):
        raise TypeError("Input must be a dictionary")

    forbidden_chars = {';', '|', '&', '`'}
    seen_ids = set()
    max_depth = 5
    max_len = 1024

    def recurse(node, depth):
        if depth > max_depth:
            raise ValueError("Maximum nesting depth exceeded")
        
        node_id = id(node)
        if node_id in seen_ids:
            raise ValueError("Circular reference detected")
        
        if isinstance(node, (dict, list)):
            seen_ids.add(node_id)
            
            if isinstance(node, dict):
                for k, v in node.items():
                    if not isinstance(k, str):
                        raise TypeError("Dictionary keys must be strings")
                    recurse(v, depth + 1)
            else:  # list
                for item in node:
                    recurse(item, depth + 1)
            
            seen_ids.remove(node_id)
        elif isinstance(node, str):
            if len(node) > max_len:
                raise ValueError("String length exceeds maximum limit")
            if any(char in forbidden_chars for char in node):
                raise ValueError("String contains forbidden shell metacharacters")
        else:
            raise TypeError("Unsupported data type")

    recurse(payload, 1)
    return payload