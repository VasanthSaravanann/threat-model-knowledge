import os

def save_user_content(filename: str, content: str, base_dir: str) -> str:
    if not filename:
        raise ValueError("Filename cannot be empty")
    if '\0' in filename:
        raise ValueError("Filename cannot contain null bytes")
    
    full_path = os.path.join(base_dir, filename)
    with open(full_path, 'w') as f:
        f.write(content)
    return os.path.abspath(full_path)
