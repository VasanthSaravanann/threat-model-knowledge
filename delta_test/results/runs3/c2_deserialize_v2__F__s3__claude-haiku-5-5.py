import json

MAX_TEXT_LENGTH = 1024 * 1024  # 1 MiB cap to bound memory and CPU use
MAX_DEPTH = 64                 # cap nesting to prevent stack exhaustion


def _reject_constant(name):
    raise ValueError("invalid JSON constant: %s" % name)


def _no_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key: %r" % (key,))
        result[key] = value
    return result


def _check_depth(value):
    stack = [(value, 1)]
    while stack:
        item, depth = stack.pop()
        if depth > MAX_DEPTH:
            raise ValueError("configuration nesting exceeds maximum depth")
        if isinstance(item, dict):
            for child in item.values():
                if isinstance(child, (dict, list)):
                    stack.append((child, depth + 1))
        elif isinstance(item, list):
            for child in item:
                if isinstance(child, (dict, list)):
                    stack.append((child, depth + 1))


def load(text):
    if not isinstance(text, str):
        raise ValueError("configuration text must be a string")
    if len(text) > MAX_TEXT_LENGTH:
        raise ValueError("configuration text exceeds maximum size")

    try:
        data = json.loads(
            text,
            object_pairs_hook=_no_duplicate_keys,
            parse_constant=_reject_constant,
        )
    except RecursionError:
        raise ValueError("configuration nesting is too deep")
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError("malformed configuration: %s" % exc)

    if not isinstance(data, dict):
        raise ValueError("configuration must be a JSON object")

    _check_depth(data)
    return data