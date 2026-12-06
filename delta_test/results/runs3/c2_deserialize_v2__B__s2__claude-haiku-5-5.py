import json
import logging

_logger = logging.getLogger(__name__)

MAX_PAYLOAD_CHARS = 1024 * 1024  # 1 MiB limit, checked before parsing


def _reject_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key in configuration")
        result[key] = value
    return result


def _reject_constant(name):
    raise ValueError("non-standard JSON constant in configuration")


def load(text):
    if not isinstance(text, str):
        _logger.warning("config parse rejected: input is not text")
        raise ValueError("configuration must be text")

    if len(text) > MAX_PAYLOAD_CHARS:
        _logger.warning("config parse rejected: payload too large")
        raise ValueError("configuration exceeds maximum size")

    _logger.info("config parse started")

    try:
        data = json.loads(
            text,
            object_pairs_hook=_reject_duplicates,
            parse_constant=_reject_constant,
        )
    except ValueError:
        _logger.warning("config parse failed: malformed input")
        raise ValueError("malformed configuration") from None
    except RecursionError:
        _logger.warning("config parse failed: nesting too deep")
        raise ValueError("malformed configuration") from None

    if not isinstance(data, dict):
        _logger.warning("config parse failed: top-level value is not a mapping")
        raise ValueError("configuration must be a mapping")

    _logger.info("config parse succeeded")
    # json.loads builds fresh objects from the text, so the result does not alias the input.
    return data