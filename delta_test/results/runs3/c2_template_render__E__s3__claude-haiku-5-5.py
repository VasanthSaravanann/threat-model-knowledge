import re
from collections.abc import Mapping

_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")
MAX_TEMPLATE_LENGTH = 65536
MAX_OUTPUT_LENGTH = 1048576


def render(template, values):
    if not isinstance(template, str):
        raise TypeError("template must be a str")
    if not isinstance(values, Mapping):
        raise TypeError("values must be a mapping")
    if len(template) > MAX_TEMPLATE_LENGTH:
        raise ValueError("template exceeds maximum length")

    def _substitute(match):
        name = match.group(1)
        if name not in values:
            raise KeyError(name)
        return str(values[name])

    result = _PLACEHOLDER.sub(_substitute, template)
    if len(result) > MAX_OUTPUT_LENGTH:
        raise ValueError("rendered output exceeds maximum length")
    return result