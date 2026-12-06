import json

_MAX_INPUT_CHARS = 1024 * 1024
_MAX_DEPTH = 100


def _reject_constant(name):
    raise ValueError("non-standard JSON constant not allowed")


def _reject_duplicate_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key in configuration")
        result[key] = value
    return result


def _check_depth(obj, depth=0):
    if depth > _MAX_DEPTH:
        raise ValueError("configuration nesting too deep")
    if isinstance(obj, dict):
        for value in obj.values():
            _check_depth(value, depth + 1)
    elif isinstance(obj, list):
        for item in obj:
            _check_depth(item, depth + 1)


def load(text):
    if not isinstance(text, str):
        raise ValueError("configuration text must be a string")
    if len(text) > _MAX_INPUT_CHARS:
        raise ValueError("configuration text exceeds maximum size")
    try:
        data = json.loads(
            text,
            parse_constant=_reject_constant,
            object_pairs_hook=_reject_duplicate_pairs,
        )
    except ValueError:
        raise ValueError("malformed configuration text") from None
    except RecursionError:
        raise ValueError("malformed configuration text") from None
    if not isinstance(data, dict):
        raise ValueError("configuration must be a JSON object")
    try:
        _check_depth(data)
    except RecursionError:
        raise ValueError("configuration nesting too deep") from None
    return data