import re

MAX_TEMPLATE_LENGTH = 10000
_PLACEHOLDER = re.compile(r"\{([^{}]*)\}")


def render(template, values):
    if len(template) > MAX_TEMPLATE_LENGTH:
        raise KeyError("template exceeds maximum length")

    def _replace(match):
        name = match.group(1)
        if "." in name or "[" in name or "]" in name:
            raise KeyError(f"placeholder {name!r} uses attribute or index access, which is refused")
        if name not in values:
            raise KeyError(name)
        return str(values[name])

    return _PLACEHOLDER.sub(_replace, template)