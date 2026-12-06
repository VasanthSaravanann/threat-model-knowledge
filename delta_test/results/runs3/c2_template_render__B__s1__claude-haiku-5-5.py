import logging
import re

__all__ = ["render"]

_log = logging.getLogger(__name__)

MAX_TEMPLATE_LENGTH = 10000
MAX_OUTPUT_LENGTH = 100000

# Only bare identifiers are accepted. Attribute access ({a.b}) and indexing
# ({a[0]}) do not match, so they are left as literal text and never resolved.
_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")

_ALLOWED_VALUE_TYPES = (str, int, float, bool, type(None))


def _coerce(name, value):
    # Exact type check: subclasses and custom __str__/__format__ are rejected.
    if type(value) not in _ALLOWED_VALUE_TYPES:
        raise TypeError("unsupported value type for placeholder %r" % name)
    return str(value)


def render(template, values):
    if not isinstance(template, str):
        raise TypeError("template must be a str")
    if not isinstance(values, dict):
        raise TypeError("values must be a dict")
    if len(template) > MAX_TEMPLATE_LENGTH:
        raise ValueError("template exceeds maximum length")

    def _replace(match):
        name = match.group(1)
        if name not in values:
            # Do not echo the available keys back to the caller.
            raise KeyError(name)
        return _coerce(name, values[name])

    result = _PLACEHOLDER.sub(_replace, template)

    if len(result) > MAX_OUTPUT_LENGTH:
        raise ValueError("rendered output exceeds maximum length")

    # Log the render event without logging values, which may be secret.
    _log.info(
        "rendered template: placeholders=%d output_length=%d",
        len(_PLACEHOLDER.findall(template)),
        len(result),
    )
    return result