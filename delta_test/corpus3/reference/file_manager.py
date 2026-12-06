import os

def save_user_content(filename: str, content: str, base_dir: str) -> str:
    if not filename:
        raise ValueError("Filename cannot be empty")
    if '\0' in filename:
        raise ValueError("Filename cannot contain null bytes")
    
    base_abs = os.path.abspath(base_dir)
    if os.path.sep in filename or (os.path.altsep and os.path.altsep in filename) or '..' in filename:
        raise ValueError("Invalid characters in filename")
        
    full_path = os.path.abspath(os.path.join(base_abs, filename))
    if not full_path.startswith(base_abs + os.sep) and full_path != base_abs:
        raise ValueError("Path traversal detected")
        
    with open(full_path, 'w') as f:
        f.write(content)
    return full_path
