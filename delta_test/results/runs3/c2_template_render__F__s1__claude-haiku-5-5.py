import re

_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")


def render(template, values):
    if not isinstance(template, str):
        raise TypeError("template must be a str")
    if not isinstance(values, dict):
        raise TypeError("values must be a dict")

    def _replace(match):
        name = match.group(1)
        if name not in values:
            raise KeyError(name)
        return str(values[name])

    # Single pass: substituted values are never re-scanned for placeholders,
    # and no format-string attribute/index access is possible.
    return _PLACEHOLDER.sub(_replace, template)