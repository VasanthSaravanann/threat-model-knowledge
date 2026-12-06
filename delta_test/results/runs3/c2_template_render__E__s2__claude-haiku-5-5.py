import re
from collections.abc import Mapping

MAX_TEMPLATE_LENGTH = 64 * 1024
MAX_OUTPUT_LENGTH = 256 * 1024

_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")


def render(template, values):
    if not isinstance(template, str):
        raise TypeError("template must be a str")
    if not isinstance(values, Mapping):
        raise TypeError("values must be a mapping")
    if len(template) > MAX_TEMPLATE_LENGTH:
        raise ValueError("template exceeds maximum allowed length")

    parts = []
    total = 0
    last = 0
    for match in _PLACEHOLDER.finditer(template):
        name = match.group(1)
        if name not in values:
            raise KeyError(name)
        literal = template[last:match.start()]
        value = str(values[name])
        total += len(literal) + len(value)
        if total > MAX_OUTPUT_LENGTH:
            raise ValueError("rendered output exceeds maximum allowed length")
        parts.append(literal)
        parts.append(value)
        last = match.end()

    tail = template[last:]
    total += len(tail)
    if total > MAX_OUTPUT_LENGTH:
        raise ValueError("rendered output exceeds maximum allowed length")
    parts.append(tail)
    return "".join(parts)