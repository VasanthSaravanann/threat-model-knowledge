import json

MAX_INPUT_BYTES = 1024 * 1024  # 1 MiB size limit, checked before parsing


def _reject_constant(name):
    raise ValueError("non-standard JSON constant refused: %s" % name)


def _no_duplicates_hook(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key refused: %r" % (key,))
        result[key] = value
    return result


def load(text):
    if not isinstance(text, str):
        raise ValueError("input must be a text string")

    try:
        size = len(text.encode("utf-8"))
    except UnicodeEncodeError as exc:
        raise ValueError("input is not valid text: %s" % exc) from None
    if size > MAX_INPUT_BYTES:
        raise ValueError("input exceeds size limit of %d bytes" % MAX_INPUT_BYTES)

    try:
        value = json.loads(
            text,
            object_pairs_hook=_no_duplicates_hook,
            parse_constant=_reject_constant,
        )
    except RecursionError:
        raise ValueError("input nesting is too deep") from None
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError("malformed input: %s" % exc) from None

    if not isinstance(value, dict):
        raise ValueError("top-level value must be a mapping")

    return value