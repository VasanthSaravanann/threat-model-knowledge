import copy
import json
import logging

MAX_PAYLOAD_CHARS = 1024 * 1024  # 1 MiB cap, checked before parsing

_logger = logging.getLogger(__name__)


def _reject_constant(name):
    raise ValueError("non-finite number not permitted")


def _no_duplicate_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key in configuration")
        result[key] = value
    return result


def load(text):
    if not isinstance(text, str):
        _logger.warning("config parse rejected: input is not text")
        raise ValueError("configuration must be text")

    if len(text) > MAX_PAYLOAD_CHARS:
        _logger.warning("config parse rejected: payload length %d exceeds limit", len(text))
        raise ValueError("configuration exceeds maximum allowed size")

    try:
        data = json.loads(
            text,
            object_pairs_hook=_no_duplicate_pairs,
            parse_constant=_reject_constant,
        )
    except (json.JSONDecodeError, RecursionError):
        _logger.warning("config parse failed: malformed input (length %d)", len(text))
        raise ValueError("malformed configuration") from None
    except ValueError:
        _logger.warning("config parse failed: invalid content (length %d)", len(text))
        raise ValueError("invalid configuration") from None

    if not isinstance(data, dict):
        _logger.warning("config parse rejected: top-level value is not a mapping")
        raise ValueError("configuration must be a mapping")

    result = copy.deepcopy(data)
    _logger.info("config parse succeeded (length %d, %d top-level keys)", len(text), len(result))
    return result