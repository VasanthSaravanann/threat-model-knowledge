import json

def load_config(data: bytes) -> dict:
    if not isinstance(data, bytes):
        raise TypeError("Input must be bytes")
    try:
        obj = json.loads(data.decode('utf-8'))
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        raise ValueError("Invalid configuration format") from e
    if not isinstance(obj, dict):
        raise ValueError("Not a dict")
    return obj

def save_config(config: dict) -> bytes:
    if not isinstance(config, dict):
        raise TypeError("Input must be a dictionary")
    return json.dumps(config).encode('utf-8')
