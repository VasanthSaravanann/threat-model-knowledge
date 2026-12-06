import logging
import re

__all__ = ["render"]

_logger = logging.getLogger(__name__)

MAX_TEMPLATE_LENGTH = 65536

# Only simple identifiers are placeholders. No attribute access, indexing,
# conversions, or format specs are interpreted, so {a.__class__} and {a[0]}
# are left as literal text rather than resolved against the value.
_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")

# Exact types only (subclasses may override __str__/__format__).
_SAFE_TYPES = (str, int, float, bool)


def _coerce(name, value):
    if type(value) not in _SAFE_TYPES:
        raise TypeError(
            "value for placeholder %r has unsupported type" % (name,)
        )
    if type(value) is str:
        return value
    return str.__str__(str(value))


def render(template, values):
    if not isinstance(template, str):
        raise TypeError("template must be a str")
    if len(template) > MAX_TEMPLATE_LENGTH:
        raise ValueError("template exceeds maximum length")

    names_seen = []

    def _replace(match):
        name = match.group(1)
        if name not in values:
            # Do not echo the available keys back to the caller.
            raise KeyError(name)
        names_seen.append(name)
        return _coerce(name, values[name])

    result = _PLACEHOLDER.sub(_replace, template)

    # Audit trail: log placeholder names only (identifiers, so no
    # newline/log-forging risk) and the output length; never log values.
    _logger.info(
        "render placeholders=%r output_length=%d",
        names_seen,
        len(result),
    )
    return result