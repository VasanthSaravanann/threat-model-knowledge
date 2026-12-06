import re

_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]{0,63})\}")
_MAX_TEMPLATE_LEN = 100_000
_MAX_OUTPUT_LEN = 1_000_000


def render(template, values):
    if not isinstance(template, str):
        raise TypeError("template must be a str")
    if not isinstance(values, dict):
        raise TypeError("values must be a dict")
    if len(template) > _MAX_TEMPLATE_LEN:
        raise ValueError("template exceeds maximum allowed length")

    missing = []

    def _replace(match):
        name = match.group(1)
        if name not in values:
            missing.append(name)
            return ""
        value = values[name]
        if not isinstance(value, (str, int, float, bool)) and value is not None:
            raise TypeError("unsupported value type for placeholder")
        return str(value)

    result = _PLACEHOLDER.sub(_replace, template)

    if missing:
        raise KeyError(missing[0])
    if len(result) > _MAX_OUTPUT_LEN:
        raise ValueError("rendered output exceeds maximum allowed length")
    return result