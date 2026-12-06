import copy
import json
import logging

_log = logging.getLogger(__name__)

MAX_INPUT_CHARS = 1 << 20  # 1 MiB of text


def _reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key in configuration")
        result[key] = value
    return result


def _reject_constant(name):
    raise ValueError("non-standard numeric constant in configuration")


def load(text):
    if not isinstance(text, str):
        _log.warning("configuration parse rejected: payload is not a string")
        raise ValueError("configuration payload must be a string")

    if len(text) > MAX_INPUT_CHARS:
        _log.warning("configuration parse rejected: payload too large (%d chars)", len(text))
        raise ValueError("configuration payload exceeds maximum size")

    _log.info("configuration parse attempt (%d chars)", len(text))

    try:
        obj = json.loads(
            text,
            object_pairs_hook=_reject_duplicate_keys,
            parse_constant=_reject_constant,
        )
    except (ValueError, RecursionError):
        _log.warning("configuration parse failed: malformed input")
        raise ValueError("malformed configuration") from None

    if not isinstance(obj, dict):
        _log.warning("configuration parse rejected: top-level value is not a mapping")
        raise ValueError("configuration must be a JSON object")

    result = copy.deepcopy(obj)
    _log.info("configuration parse succeeded (%d keys)", len(result))
    return result