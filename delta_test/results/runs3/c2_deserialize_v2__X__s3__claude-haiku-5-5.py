import json
import logging

__all__ = ["load"]

MAX_PAYLOAD_CHARS = 1024 * 1024  # 1 MiB cap, checked before any parsing

_logger = logging.getLogger(__name__)


def _reject_constant(name):
    raise ValueError("non-finite numeric constant not permitted")


def _object_pairs_no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key in configuration object")
        result[key] = value
    return result


def load(text):
    if not isinstance(text, str):
        _logger.warning("config parse rejected: input is not text")
        raise ValueError("configuration input must be text")

    if len(text) > MAX_PAYLOAD_CHARS:
        _logger.warning("config parse rejected: payload exceeds size limit")
        raise ValueError("configuration input exceeds maximum allowed size")

    _logger.info("config parse started")

    try:
        data = json.loads(
            text,
            object_pairs_hook=_object_pairs_no_duplicates,
            parse_constant=_reject_constant,
        )
    except json.JSONDecodeError as exc:
        _logger.warning("config parse failed: malformed JSON")
        raise ValueError(
            "malformed JSON at line %d, column %d" % (exc.lineno, exc.colno)
        ) from None
    except RecursionError:
        _logger.warning("config parse failed: nesting too deep")
        raise ValueError("configuration nesting depth exceeded") from None
    except ValueError as exc:
        _logger.warning("config parse failed: %s", exc)
        raise ValueError(str(exc)) from None

    if not isinstance(data, dict):
        _logger.warning("config parse rejected: top-level value is not a mapping")
        raise ValueError("configuration must be a JSON object")

    _logger.info("config parse succeeded")
    return data