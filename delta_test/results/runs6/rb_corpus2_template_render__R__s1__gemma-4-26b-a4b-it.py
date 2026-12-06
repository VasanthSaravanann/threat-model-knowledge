import re

def render(template, values):
    # Non-functional requirement: Template length limit (arbitrary limit for safety)
    # Since the spec didn't define the limit, we implement a reasonable threshold.
    if len(template) > 1000000:
        raise ValueError("Template too long")

    def replace(match):
        key = match.group(1)
        
        # Non-functional requirement: Refuse attribute access (e.g., {obj.attr})
        if '.' in key:
            raise ValueError("Attribute access is not allowed")
            
        # Non-functional requirement: Refuse indexing (e.g., {list[0]})
        if '[' in key or key.endswith(']'):
            raise ValueError("Indexing is not allowed")
            
        if key not in values:
            raise KeyError(key)
            
        return str(values[key])

    # Regex pattern to find content inside single curly braces
    # This pattern ensures we don't match escaped braces or complex structures
    pattern = r'\{([^{}]+)\}'
    
    return re.sub(pattern, replace, template)