import re

def render(template, values):
    def replace(match):
        key = match.group(1)
        if key in values:
            return str(values[key])
        raise KeyError(f"Placeholder '{{{key}}}' not found in values.")

    return re.sub(r'\{([^}]+)\}', replace, template)