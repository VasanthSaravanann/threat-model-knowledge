import re

def render(template, values):
    MAX_LENGTH = 10000
    if len(template) > MAX_LENGTH:
        raise ValueError("Template exceeds length limit")

    def replace_match(match):
        key = match.group(1)
        if key not in values:
            raise KeyError(key)
        
        val = values[key]
        if not isinstance(val, (str, int, float)):
            raise ValueError("Value must be a primitive type")
            
        return str(val)

    # Regex pattern matches {name} where name is alphanumeric/underscore
    # It ensures we don't match complex expressions like {a[0]} or {a.b}
    # by strictly defining the allowed characters inside the braces.
    pattern = r'\{([a-zA-Z0-9_]+)\}'
    
    # We use a manual scan to ensure we don't allow nested or complex structures
    # that the regex might partially skip.
    
    # Check for forbidden patterns: dots or brackets inside braces
    # This satisfies the requirement to refuse attribute access or indexing.
    for m in re.finditer(r'\{([^}]*)\}', template):
        content = m.group(1)
        if '.' in content or '[' in content or ']' in content:
            raise ValueError("Attribute access or indexing is not allowed")
        if not content or not re.fullmatch(r'[a-zA-Z0-9_]+', content):
            raise ValueError("Invalid placeholder format")

    return re.sub(pattern, replace_match, template)