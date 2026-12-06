import json

MAX_INPUT_SIZE = 1024 * 1024  # 1 MiB


def _reject_constant(name):
    raise ValueError("invalid JSON constant: %s" % name)


def _no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key: %r" % (key,))
        result[key] = value
    return result


def load(text):
    if not isinstance(text, str):
        raise ValueError("input must be a string")
    if len(text) > MAX_INPUT_SIZE:
        raise ValueError("input exceeds size limit")
    try:
        data = json.loads(
            text,
            object_pairs_hook=_no_duplicates,
            parse_constant=_reject_constant,
        )
    except RecursionError:
        raise ValueError("input nested too deeply")
    except ValueError:
        raise
    if not isinstance(data, dict):
        raise ValueError("top-level value must be a mapping")
    return data