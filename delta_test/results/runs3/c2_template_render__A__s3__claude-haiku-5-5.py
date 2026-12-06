import re

_PLACEHOLDER = re.compile(r"\{([^{}]+)\}")


def render(template, values):
    def _replace(match):
        name = match.group(1)
        return str(values[name])

    return _PLACEHOLDER.sub(_replace, template)