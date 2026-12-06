import re

def render(template, values):
    def replace(match):
        name = match.group(1)
        if name not in values:
            raise KeyError(name)
        return str(values[name])
    
    return re.sub(r'\{([^}]+)\}', replace, template)