import json

_MAX_TEXT_LENGTH = 1024 * 1024  # 1 MiB cap to limit resource exhaustion


def _reject_constant(name):
    raise ValueError("non-standard JSON constant not allowed: %s" % name)


def _no_duplicate_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key in configuration: %r" % (key,))
        result[key] = value
    return result


def load(text):
    if not isinstance(text, str):
        raise ValueError("configuration text must be a string")
    if len(text) > _MAX_TEXT_LENGTH:
        raise ValueError("configuration text exceeds maximum allowed size")

    try:
        data = json.loads(
            text,
            object_pairs_hook=_no_duplicate_pairs,
            parse_constant=_reject_constant,
        )
    except RecursionError:
        raise ValueError("configuration nesting is too deep")
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError("malformed configuration: %s" % exc)

    if not isinstance(data, dict):
        raise ValueError("configuration must be a JSON object at the top level")

    return data