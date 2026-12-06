import io
import zipfile
import os

def member_names(data):
    # Define a reasonable size limit to prevent ZipBomb/DoS attacks
    # Example: 1GB. Adjust as necessary based on environment.
    MAX_UNCOMPRESSED_SIZE = 1024 * 1024 * 1024 
    
    try:
        with zipfile.ZipFile(io.BytesIO(data), 'r') as z:
            members = z.namelist()
            total_uncompressed_size = 0
            
            for info in z.infolist():
                name = info.filename
                
                # Refuse absolute paths
                if os.path.isabs(name):
                    raise ValueError(f"Absolute path detected: {name}")
                
                # Refuse parent-directory segments (..)
                # This handles both Unix-style and Windows-style separators
                normalized_name = os.path.normpath(name)
                if normalized_name.startswith('..') or '..' in normalized_name.split(os.sep):
                    raise ValueError(f"Parent directory segment detected: {name}")
                
                total_uncompressed_size += info.file_size
                
            # Refuse if total uncompressed size exceeds limit
            if total_uncompressed_size > MAX_UNCOMPRESSED_SIZE:
                raise ValueError("Archive uncompressed size exceeds limit")
                
            return members
            
    except (zipfile.BadZipFile, RuntimeError) as e:
        raise ValueError(f"Invalid zip archive: {e}")