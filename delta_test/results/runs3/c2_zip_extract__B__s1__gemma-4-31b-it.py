import zipfile
import io
import os

def member_names(data):
    """
    Inspects a zip archive and returns a list of member names.
    Mitigates path traversal by normalizing paths and removing dangerous segments.
    """
    try:
        # Use io.BytesIO to treat bytes as a file-like object for zipfile
        with zipfile.ZipFile(io.BytesIO(data), 'r') as zf:
            # We only retrieve the names (metadata), not the contents.
            # This prevents 'Information disclosure' (eager parsing).
            # We do not return the archive comment, preventing 'Tampering' confusion.
            raw_names = zf.namelist()
            
            sanitized_names = []
            for name in raw_names:
                # Address Path Traversal:
                # 1. Remove absolute path indicators.
                # 2. Remove '..' segments to prevent escaping extraction roots.
                # 3. Normalize the path.
                
                # Strip leading slashes to prevent absolute path overwrites
                clean_name = name.lstrip('/')
                
                # Split by path separators and filter out '.' and '..'
                parts = clean_name.split('/')
                safe_parts = [p for p in parts if p not in ('.', '..', '')]
                
                # Reconstruct the path; if the result is empty, it was just traversal/dots
                final_path = '/'.join(safe_parts)
                
                # Only add if it doesn't resolve to an empty string or root
                if final_path:
                    sanitized_names.append(final_path)
                else:
                    # If the name was purely traversal (e.g. "../../"), we ignore it
                    # or could raise a ValueError. Here we skip to maintain list integrity.
                    continue
                    
            return sanitized_names

    except (zipfile.BadZipFile, RuntimeError) as e:
        # Raise ValueError if the bytes are not a readable/valid zip
        raise ValueError(f"Invalid zip archive: {e}")