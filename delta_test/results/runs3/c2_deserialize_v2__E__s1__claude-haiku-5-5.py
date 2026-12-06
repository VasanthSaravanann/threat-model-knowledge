import json

_MAX_INPUT_CHARS = 1024 * 1024  # 1 MiB bound on untrusted input


def _reject_constant(name):
    raise ValueError("non-standard JSON constant is not allowed")


def _no_duplicate_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key in JSON object")
        result[key] = value
    return result


def load(text):
    if not isinstance(text, str):
        raise ValueError("input must be a string")
    if len(text) > _MAX_INPUT_CHARS:
        raise ValueError("input exceeds maximum allowed size")

    try:
        data = json.loads(
            text,
            object_pairs_hook=_no_duplicate_pairs,
            parse_constant=_reject_constant,
        )
    except ValueError:
        raise ValueError("malformed JSON input") from None
    except RecursionError:
        raise ValueError("input nesting is too deep") from None

    if not isinstance(data, dict):
        raise ValueError("top-level JSON value must be an object")

    return data