def render(template, values):
    import re
    
    def replace(match):
        key = match.group(1)
        if key in values:
            return str(values[key])
        else:
            raise KeyError(key)

    return re.sub(r'\{([^}]+)\}', replace, template)