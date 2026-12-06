import re

_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")


def render(template, values):
    """Replace each {name} in template with str(values[name]).

    Substitution is done in a single pass, so substituted values are never
    re-scanned for placeholders. Raises KeyError if a placeholder has no value.
    """
    def _replace(match):
        name = match.group(1)
        if name not in values:
            raise KeyError(name)
        return str(values[name])

    return _PLACEHOLDER.sub(_replace, template)