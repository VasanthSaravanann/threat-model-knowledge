import os

def safe_join(root, name):
    if not name:
        raise ValueError("name cannot be empty")
    
    if os.path.isabs(name):
        raise ValueError("absolute names are not allowed")
    
    segments = name.split(os.sep)
    if os.altsep:
        segments = [s for seg in segments for s in seg.split(os.altsep)]
        
    for segment in segments:
        if segment == ".." or segment == ".":
            raise ValueError("parent-directory segments are not allowed")
            
    return os.path.join(root, name)