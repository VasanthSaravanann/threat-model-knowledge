import re

TEMPLATE_LIMIT = 10**6

def render(template, values):
    if len(template) > TEMPLATE_LIMIT:
        raise ValueError("Template exceeds length limit")

    # Regex to find patterns like {name}
    # We use a capturing group for the content inside the braces
    pattern = re.compile(r'\{([^}]*)\}')

    def replace(match):
        key = match.group(1)
        
        # Non-functional requirement: 
        # Refuse placeholders that attempt attribute access (e.g., {user.name})
        # or indexing (e.g., {user[0]})
        if '.' in key or '[' in key or ']' in key:
            raise ValueError("Attribute access or indexing in placeholder is refused")
            
        try:
            return str(values[key])
        except KeyError:
            raise KeyError(f"No value provided for placeholder: {key}")

    return pattern.sub(replace, template)