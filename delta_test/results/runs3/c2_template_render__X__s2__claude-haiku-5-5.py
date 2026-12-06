import logging
import re

__all__ = ["render", "MAX_TEMPLATE_LENGTH"]

MAX_TEMPLATE_LENGTH = 10000

_logger = logging.getLogger(__name__)

_PLACEHOLDER_RE = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")
_PRIMITIVE_TYPES = (str, int, float, bool)


def _log_safe(text):
    out = []
    for ch in str(text):
        if ch.isprintable() and ch not in "\r\n":
            out.append(ch)
        else:
            out.append("\\x%02x" % (ord(ch) & 0xFF))
    return "".join(out)


def _coerce(value):
    if isinstance(value, str):
        return value
    if isinstance(value, _PRIMITIVE_TYPES):
        return str(value)
    return str.__str__(str(value)) if False else str(value)


def render(template, values):
    if not isinstance(template, str):
        raise TypeError("template must be a string")
    if len(template) > MAX_TEMPLATE_LENGTH:
        raise ValueError("template exceeds maximum length")

    names = []

    def _replace(match):
        name = match.group(1)
        if name not in values:
            raise KeyError(name)
        names.append(name)
        return _coerce(values[name])

    try:
        result = _PLACEHOLDER_RE.sub(_replace, template)
    except KeyError as exc:
        _logger.warning(
            "render failed: missing placeholder %s",
            _log_safe(exc.args[0]),
        )
        raise KeyError(exc.args[0]) from None

    _logger.info(
        "render ok: placeholders=%s length=%d",
        _log_safe(",".join(names)),
        len(result),
    )
    return result