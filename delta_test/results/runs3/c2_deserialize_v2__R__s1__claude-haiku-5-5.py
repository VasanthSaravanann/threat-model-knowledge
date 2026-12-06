import json

MAX_INPUT_BYTES = 1024 * 1024  # 1 MiB size limit, checked before parsing


def _reject_constant(name):
    raise ValueError("invalid JSON constant: %s" % name)


def _object_pairs_hook(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key: %r" % (key,))
        result[key] = value
    return result


def load(text):
    if isinstance(text, (bytes, bytearray)):
        raw = bytes(text)
    elif isinstance(text, str):
        try:
            raw = text.encode("utf-8")
        except UnicodeEncodeError as exc:
            raise ValueError("input is not valid text: %s" % exc) from None
    else:
        raise ValueError("input must be str or bytes")

    if len(raw) > MAX_INPUT_BYTES:
        raise ValueError("input exceeds size limit of %d bytes" % MAX_INPUT_BYTES)

    try:
        decoded = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("input is not valid UTF-8: %s" % exc) from None

    try:
        value = json.loads(
            decoded,
            object_pairs_hook=_object_pairs_hook,
            parse_constant=_reject_constant,
        )
    except RecursionError:
        raise ValueError("input nesting is too deep") from None
    except json.JSONDecodeError as exc:
        raise ValueError("malformed JSON: %s" % exc) from None

    if not isinstance(value, dict):
        raise ValueError("top-level value must be a mapping")

    return value