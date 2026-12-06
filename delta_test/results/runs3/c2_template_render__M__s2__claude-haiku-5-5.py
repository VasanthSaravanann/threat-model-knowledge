import re

# Placeholder names are restricted to identifiers. Substitution is done with a
# regex callback rather than str.format(), so attribute or index access
# (e.g. "{x.__class__}") cannot be triggered by template content.
# The file-upload threats in the review (unrestricted upload, unbounded size,
# path traversal, path disclosure, missing attribution, client-trusted MIME)
# do not apply to a string template renderer, so no upload handling is included.
_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")


def render(template, values):
    def _replace(match):
        name = match.group(1)
        if name not in values:
            raise KeyError(name)
        return str(values[name])

    return _PLACEHOLDER.sub(_replace, template)