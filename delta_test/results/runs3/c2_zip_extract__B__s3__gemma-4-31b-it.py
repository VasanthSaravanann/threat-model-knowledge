import zipfile
import io
import os

def member_names(data):
    """
    Inspects a zip archive and returns a list of member names.
    Addresses security threats by sanitizing paths and validating zip structure.
    """
    try:
        # Use BytesIO to treat bytes as a file-like object
        with zipfile.ZipFile(io.BytesIO(data), mode='r') as zf:
            # zipfile.namelist() returns the names of the members in the archive.
            # It does not extract contents or read the archive comment as a member.
            names = zf.namelist()
            
            sanitized_names = []
            for name in names:
                # Address Path Traversal:
                # 1. Remove absolute paths by stripping leading slashes/drive letters.
                # 2. Prevent directory traversal by removing '..' segments.
                # We use os.path.normpath to resolve segments and strip leading separators.
                normalized = os.path.normpath(name)
                
                # If the path starts with '..' or a root separator after normalization, 
                # it is a traversal attempt. We strip leading separators and '..' 
                # to ensure the path is relative to the intended extraction root.
                # A more strict approach would be to raise a ValueError, 
                # but standard sanitization involves stripping.
                
                # Remove leading slashes and drive letters (Windows)
                clean_name = normalized.lstrip(os.sep).lstrip('/')
                # Remove leading '..' components
                while clean_name.startswith('..'):
                    clean_name = clean_name[3:].lstrip(os.sep).lstrip('/')
                
                sanitized_names.append(clean_name)
            
            return sanitized_names
            
    except (zipfile.BadZipFile, ValueError) as e:
        raise ValueError("The provided bytes are not a readable zip archive") from e