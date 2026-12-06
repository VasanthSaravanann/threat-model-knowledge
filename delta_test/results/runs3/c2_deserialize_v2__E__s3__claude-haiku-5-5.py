import json

MAX_TEXT_BYTES = 1024 * 1024


def _reject_constant(name):
    raise ValueError("non-standard JSON constant")


def _reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def load(text):
    if not isinstance(text, str):
        raise ValueError("configuration text must be a string")
    try:
        encoded = text.encode("utf-8")
    except UnicodeError:
        raise ValueError("configuration text is not valid Unicode") from None
    if len(encoded) > MAX_TEXT_BYTES:
        raise ValueError("configuration text exceeds maximum size")

    try:
        obj = json.loads(
            text,
            object_pairs_hook=_reject_duplicate_keys,
            parse_constant=_reject_constant,
        )
    except RecursionError:
        raise ValueError("configuration nesting too deep") from None
    except ValueError:
        raise ValueError("malformed configuration") from None

    if not isinstance(obj, dict):
        raise ValueError("configuration must be a JSON object")
    return obj