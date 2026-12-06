import json

MAX_SIZE = 1048576  # 1MB limit

def parse_config(text):
    if not isinstance(text, str):
        raise ValueError("Input must be a string")
    
    if len(text) > MAX_SIZE:
        raise ValueError("Payload size exceeds limit")

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON format")

    if not isinstance(data, dict):
        raise ValueError("Parsed value is not a JSON object")

    forbidden_keys = {"__reduce__", "eval", "exec", "system"}

    def check_forbidden(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k in forbidden_keys:
                    raise ValueError(f"Forbidden key detected: {k}")
                check_forbidden(v)
        elif isinstance(obj, list):
            for item in obj:
                check_forbidden(item)

    check_forbidden(data)
    return data