import re

_PLACEHOLDER = re.compile(r'\{([^{}]+)\}')


def render(template, values):
    # Single-pass substitution: values are inserted verbatim and never
    # re-scanned for placeholders. No str.format() is used, so attribute
    # and index access inside braces cannot reach object internals.
    def _replace(match):
        name = match.group(1)
        return str(values[name])  # raises KeyError if the name is missing

    return _PLACEHOLDER.sub(_replace, template)