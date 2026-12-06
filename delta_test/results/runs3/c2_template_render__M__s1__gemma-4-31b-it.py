import re

def render(template, values):
    def replace(match):
        name = match.group(1)
        try:
            return str(values[name])
        except KeyError:
            raise KeyError(f"Placeholder '{name}' has no value in the provided values dictionary.")

    return re.sub(r'\{([^}]+)\}', replace, template)