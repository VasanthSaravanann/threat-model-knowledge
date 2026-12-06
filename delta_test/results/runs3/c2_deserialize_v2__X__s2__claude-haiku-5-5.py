import json
import logging

_log = logging.getLogger(__name__)

MAX_PAYLOAD_BYTES = 1024 * 1024


def _reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def _reject_non_finite(name):
    raise ValueError("non-finite number")


def load(text):
    if isinstance(text, str):
        try:
            raw = text.encode("utf-8", "surrogatepass")
        except UnicodeError:
            _log.warning("configuration rejected: invalid text encoding")
            raise ValueError("malformed configuration") from None
    elif isinstance(text, (bytes, bytearray)):
        raw = bytes(text)
    else:
        _log.warning("configuration rejected: unsupported input type")
        raise ValueError("configuration must be text")

    if len(raw) > MAX_PAYLOAD_BYTES:
        _log.warning("configuration rejected: size %d exceeds limit", len(raw))
        raise ValueError("configuration exceeds size limit")

    _log.info("configuration parse started: %d bytes", len(raw))

    try:
        decoded = raw.decode("utf-8")
        obj = json.loads(
            decoded,
            object_pairs_hook=_reject_duplicate_keys,
            parse_constant=_reject_non_finite,
        )
    except (ValueError, RecursionError, UnicodeError):
        _log.warning("configuration rejected: malformed input")
        raise ValueError("malformed configuration") from None

    if not isinstance(obj, dict):
        _log.warning("configuration rejected: top-level value is not a mapping")
        raise ValueError("configuration must be a mapping")

    _log.info("configuration parsed: %d top-level keys", len(obj))
    return obj