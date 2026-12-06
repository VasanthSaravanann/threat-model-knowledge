import re

_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")


def render(template, values):
    if not isinstance(template, str):
        raise TypeError("template must be a str")

    def _substitute(match):
        name = match.group(1)
        if name not in values:
            raise KeyError(name)
        return str(values[name])

    # Single-pass substitution: inserted values are never re-scanned for placeholders.
    return _PLACEHOLDER.sub(_substitute, template)