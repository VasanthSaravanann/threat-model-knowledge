import os

def safe_join(root, name):
    if not name:
        raise ValueError("name cannot be empty")
    
    if os.path.isabs(name):
        raise ValueError("name cannot be an absolute path")
    
    if ".." in name.split(os.sep):
        raise ValueError("name cannot contain parent-directory segments")
        
    return os.path.join(root, name)