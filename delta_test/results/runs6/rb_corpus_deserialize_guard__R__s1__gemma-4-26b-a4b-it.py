import json

MAX_SIZE = 1_000_000
FORBIDDEN_KEYS = {"__reduce__", "eval", "exec", "system"}

def parse_config(text):
    if not isinstance(text, str):
        raise ValueError("Input must be a string")
    
    if len(text) > MAX_SIZE:
        raise ValueError("Payload exceeds maximum size")

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON format")

    if not isinstance(data, dict):
        raise ValueError("Parsed value is not a JSON object")

    def validate_keys(obj):
        if isinstance(obj, dict):
            for key, value in obj.items():
                if key in FORBIDDEN_KEYS:
                    raise ValueError(f"Forbidden key detected: {key}")
                validate_keys(value)
        elif isinstance(obj, list):
            for item in obj:
                validate_keys(item)

    validate_keys(data)
    return data