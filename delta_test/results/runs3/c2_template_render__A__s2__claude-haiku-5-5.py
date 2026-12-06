import re

_PLACEHOLDER = re.compile(r"\{([^{}]+)\}")


def render(template, values):
    def _replace(match):
        name = match.group(1)
        if name not in values:
            raise KeyError(name)
        return str(values[name])

    return _PLACEHOLDER.sub(_replace, template)