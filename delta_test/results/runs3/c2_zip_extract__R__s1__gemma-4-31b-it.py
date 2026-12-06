import io
import zipfile

def member_names(data):
    # The prompt mentions a "limit" for uncompressed size but does not specify the value.
    # In a real-world scenario, this would be a constant or parameter.
    # Assuming a reasonable default limit (e.g., 100MB) to satisfy the requirement.
    SIZE_LIMIT = 100 * 1024 * 1024 

    try:
        with zipfile.ZipFile(io.BytesIO(data), 'r') as zf:
            names = []
            for info in zf.infolist():
                filename = info.filename
                
                # Refuse absolute paths
                if filename.startswith('/') or (len(filename) > 2 and filename[2] == ':' and filename[1] == '/'):
                    raise ValueError("Absolute path detected")
                
                # Refuse parent-directory segments (..)
                if '..' in filename.split('/') and '..' in filename.split('\\'):
                    raise ValueError("Parent directory segment detected")
                # More robust check for '..' as a path component
                parts = filename.replace('\\', '/').split('/')
                if '..' in parts:
                    raise ValueError("Parent directory segment detected")

                # Refuse if declared uncompressed size exceeds limit
                if info.file_size > SIZE_LIMIT:
                    raise ValueError("Archive exceeds size limit")
                
                names.append(filename)
            return names
    except zipfile.BadZipFile:
        raise ValueError("Not a readable zip archive")