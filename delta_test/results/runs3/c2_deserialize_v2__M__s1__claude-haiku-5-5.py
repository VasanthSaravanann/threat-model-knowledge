import json

MAX_CONFIG_CHARS = 1024 * 1024


def _reject_constant(name):
    raise ValueError("malformed configuration")


def load(text):
    if not isinstance(text, str):
        raise ValueError("malformed configuration")
    if len(text) > MAX_CONFIG_CHARS:
        raise ValueError("malformed configuration")
    try:
        data = json.loads(text, parse_constant=_reject_constant)
    except (json.JSONDecodeError, RecursionError, TypeError, ValueError):
        raise ValueError("malformed configuration") from None
    if not isinstance(data, dict):
        raise ValueError("malformed configuration")
    return data