import re

MAX_TEMPLATE_LENGTH = 10000

_PLACEHOLDER = re.compile(r"\{([^{}]*)\}")


def render(template, values):
    if not isinstance(template, str):
        raise TypeError("template must be a string")
    if len(template) > MAX_TEMPLATE_LENGTH:
        raise ValueError("template exceeds maximum length of %d" % MAX_TEMPLATE_LENGTH)

    def _replace(match):
        name = match.group(1)
        if "." in name:
            raise ValueError("attribute access in placeholder is not allowed: %r" % name)
        if "[" in name or "]" in name:
            raise ValueError("indexing in placeholder is not allowed: %r" % name)
        return str(values[name])

    return _PLACEHOLDER.sub(_replace, template)