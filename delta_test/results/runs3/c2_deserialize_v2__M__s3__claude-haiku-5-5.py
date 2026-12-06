import json

MAX_CONFIG_CHARS = 1024 * 1024


def load(text):
    if not isinstance(text, str):
        raise ValueError("malformed configuration")
    if len(text) > MAX_CONFIG_CHARS:
        raise ValueError("configuration too large")
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, RecursionError):
        raise ValueError("malformed configuration") from None
    if not isinstance(data, dict):
        raise ValueError("malformed configuration")
    return data