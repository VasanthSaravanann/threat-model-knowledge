import json


def load(text):
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, TypeError) as exc:
        raise ValueError(f"malformed JSON input: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("configuration must be a JSON object (mapping)")
    return data