import json
import logging

MAX_CONFIG_BYTES = 1024 * 1024  # 1 MiB limit, enforced before parsing

_logger = logging.getLogger(__name__)


def _reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key in configuration")
        result[key] = value
    return result


def _reject_constant(name):
    raise ValueError("non-standard JSON constant in configuration")


def load(text):
    if isinstance(text, (bytes, bytearray)):
        size = len(text)
    elif isinstance(text, str):
        size = len(text.encode("utf-8", errors="replace"))
    else:
        raise ValueError("configuration must be text")

    if size > MAX_CONFIG_BYTES:
        _logger.warning("configuration rejected: size %d exceeds limit", size)
        raise ValueError("configuration exceeds maximum allowed size")

    _logger.info("configuration parse attempt: %d bytes", size)

    if isinstance(text, (bytes, bytearray)):
        try:
            text = bytes(text).decode("utf-8")
        except UnicodeDecodeError:
            _logger.warning("configuration parse failed: invalid encoding")
            raise ValueError("configuration is not valid UTF-8") from None

    try:
        data = json.loads(
            text,
            object_pairs_hook=_reject_duplicate_keys,
            parse_constant=_reject_constant,
        )
    except (json.JSONDecodeError, RecursionError):
        _logger.warning("configuration parse failed: malformed input")
        raise ValueError("malformed configuration") from None
    except ValueError:
        _logger.warning("configuration parse failed: invalid content")
        raise ValueError("malformed configuration") from None

    if not isinstance(data, dict):
        _logger.warning("configuration parse failed: top-level value is not a mapping")
        raise ValueError("configuration must be a mapping")

    _logger.info("configuration parse succeeded")
    return data