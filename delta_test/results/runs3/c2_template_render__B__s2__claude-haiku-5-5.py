import logging
import re

__all__ = ["render"]

_LOG = logging.getLogger(__name__)

MAX_TEMPLATE_LENGTH = 10_000
MAX_NAME_LENGTH = 64

# Only plain identifiers are placeholders. No attribute access, indexing,
# format specs, or conversions are recognised, so nothing is evaluated.
_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]{0,%d})\}" % (MAX_NAME_LENGTH - 1))

# Only builtin scalar types are rendered. Their str() is fixed and cannot
# be overridden by user code through a subclass or a custom __format__.
_ALLOWED_TYPES = (str, int, float, bool, type(None))


def _coerce(name, value):
    if type(value) not in _ALLOWED_TYPES:
        raise TypeError(
            "value for placeholder %r has unsupported type %s"
            % (name, type(value).__name__)
        )
    return str(value)


def render(template, values):
    if not isinstance(template, str):
        raise TypeError("template must be a str")
    if len(template) > MAX_TEMPLATE_LENGTH:
        raise ValueError("template exceeds maximum length")

    rendered_names = []

    def _replace(match):
        name = match.group(1)
        try:
            raw = values[name]
        except KeyError:
            # Do not echo the available keys in the error.
            raise KeyError(name) from None
        rendered_names.append(name)
        return _coerce(name, raw)

    result = _PLACEHOLDER.sub(_replace, template)

    # Audit trail: record which placeholders were filled, never their values.
    _LOG.info(
        "rendered template (length=%d) with placeholders=%s",
        len(template),
        sorted(set(rendered_names)),
    )
    return result