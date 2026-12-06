import re

def render(template, values):
    """
    Renders a template by replacing {name} with values[name].
    Prevents attribute access, indexing, and format specifiers by 
    avoiding str.format() and using a strict regex-based replacement.
    """
    # Regex matches exactly '{' followed by alphanumeric/underscore and '}'
    # This prevents {a.__class__}, {a[0]}, and {a:format}
    pattern = re.compile(r'\{([a-zA-Z0-9_]+)\}')
    
    def replace(match):
        key = match.group(1)
        try:
            # Direct lookup ensures no attribute/index access
            # and no leakage of other keys in the KeyError exception
            return str(values[key])
        except KeyError:
            # Raise a clean KeyError without echoing the values dictionary
            raise KeyError(f"Placeholder '{key}' has no value")

    return pattern.sub(replace, template)