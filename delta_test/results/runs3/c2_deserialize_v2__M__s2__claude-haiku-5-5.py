import json

MAX_CONFIG_BYTES = 1024 * 1024


def load(text):
    if not isinstance(text, (str, bytes, bytearray)):
        raise ValueError("configuration must be text")
    if len(text) > MAX_CONFIG_BYTES:
        raise ValueError("configuration exceeds maximum size")
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, RecursionError, UnicodeDecodeError):
        raise ValueError("malformed configuration") from None
    if not isinstance(data, dict):
        raise ValueError("configuration must be a JSON object")
    return data