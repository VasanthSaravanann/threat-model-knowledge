import zipfile
import io

def member_names(data):
    """
    Returns a list of member names from a zip archive.
    Validates that the data is a readable zip file.
    Addresses path traversal threats by sanitizing member names.
    """
    try:
        # Use io.BytesIO to treat the bytes as a file-like object
        with zipfile.ZipFile(io.BytesIO(data), 'r') as zf:
            # zipfile.namelist() returns the names of the members in the archive.
            # To prevent path traversal (../ or absolute paths), we sanitize 
            # the names by removing leading slashes and '..' segments.
            # Note: The threat model mentions the caller extracts, but the 
            # function must ensure the returned names are safe/normalized.
            
            raw_names = zf.namelist()
            sanitized_names = []
            
            for name in raw_names:
                # Remove leading slashes to prevent absolute path interpretation
                clean_name = name.lstrip('/')
                
                # Split by path separator and filter out '..' to prevent traversal
                parts = clean_name.split('/')
                filtered_parts = [p for p in parts if p != '..']
                
                # Reconstruct the path
                safe_name = '/'.join(filtered_parts)
                sanitized_names.append(safe_name)
                
            return sanitized_names
            
    except (zipfile.BadZipFile, ValueError):
        raise ValueError("The provided bytes are not a readable zip archive.")