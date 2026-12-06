import zipfile
import io

def member_names(data):
    """
    Returns a list of member names from a zip archive.
    Addresses path traversal by sanitizing member names.
    Ensures the data is a valid zip file.
    """
    try:
        with zipfile.ZipFile(io.BytesIO(data), 'r') as zf:
            names = zf.namelist()
            
            sanitized_names = []
            for name in names:
                # Prevent path traversal: 
                # 1. Remove leading slashes (absolute paths)
                # 2. Remove '..' segments (relative traversal)
                # We normalize the path to ensure it stays within a conceptual root
                clean_name = name.lstrip('/')
                
                # Split by directory separators and filter out empty or '..' components
                parts = []
                for part in clean_name.split('/'):
                    if part == '..' or part == '.':
                        continue
                    parts.append(part)
                
                sanitized_names.append('/'.join(parts))
                
            return sanitized_names
    except (zipfile.BadZipFile, ValueError):
        raise ValueError("The provided bytes are not a readable zip archive.")