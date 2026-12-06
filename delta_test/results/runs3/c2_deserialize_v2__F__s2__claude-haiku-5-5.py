import json

_MAX_INPUT_CHARS = 1024 * 1024  # reject oversized input to limit resource use


def _reject_constant(name):
    raise ValueError("non-standard JSON constant not allowed: %r" % (name,))


def _no_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key in object: %r" % (key,))
        result[key] = value
    return result


def load(text):
    if isinstance(text, (bytes, bytearray)):
        try:
            text = bytes(text).decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ValueError("input is not valid UTF-8") from exc
    elif not isinstance(text, str):
        raise ValueError("input must be str or bytes")

    if len(text) > _MAX_INPUT_CHARS:
        raise ValueError("input exceeds maximum allowed size")

    try:
        data = json.loads(
            text,
            parse_constant=_reject_constant,
            object_pairs_hook=_no_duplicate_keys,
        )
    except RecursionError as exc:
        raise ValueError("input nesting is too deep") from exc
    except ValueError as exc:
        raise ValueError("malformed JSON: %s" % (exc,)) from exc

    if not isinstance(data, dict):
        raise ValueError("top-level JSON value must be an object")

    return data