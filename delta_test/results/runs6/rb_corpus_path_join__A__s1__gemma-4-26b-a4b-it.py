import os

def safe_join(root, name):
    if not name:
        raise ValueError("name cannot be empty")
    
    root = root.rstrip(os.sep).rstrip('/')
    name = name.lstrip(os.sep).lstrip('/')
    
    if not root:
        return name
    
    return f"{root}/{name}"