import zipfile
import io

def member_names(data):
    """
    Returns a list of member names from a zip archive.
    Addresses path traversal by normalizing paths and removing dangerous segments.
    """
    try:
        with zipfile.ZipFile(io.BytesIO(data), 'r') as zf:
            names = zf.namelist()
    except zipfile.BadZipFile:
        raise ValueError("The provided bytes are not a readable zip archive.")

    sanitized_names = []
    for name in names:
        # Prevent path traversal:
        # 1. Remove leading slashes (absolute paths)
        # 2. Remove '..' segments (relative path traversal)
        # This ensures that if the caller uses these names for extraction, 
        # they cannot escape the intended destination directory.
        
        # Remove absolute path indicators
        clean_name = name.lstrip('/')
        
        # Split and filter out '..' to prevent directory traversal
        parts = clean_name.split('/')
        safe_parts = [p for p in parts if p != '..']
        
        # Reconstruct the path
        final_name = '/'.join(safe_parts)
        sanitized_names.append(final_name)

    return sanitized_names