import io
import zipfile

def member_names(data):
    # Limit for uncompressed size to prevent ZipBomb/DoS (e.g., 1GB)
    MAX_UNCOMPRESSED_SIZE = 1024 * 1024 * 1024
    
    try:
        # Use io.BytesIO to treat bytes as a file-like object
        with zipfile.ZipFile(io.BytesIO(data), 'r') as zf:
            infolist = zf.infolist()
            
            total_uncompressed_size = 0
            names = []
            
            for info in infolist:
                name = info.filename
                
                # Refuse absolute paths
                if name.startswith('/') or (len(name) > 2 and name[1:3] == ':\\'):
                    raise ValueError("Absolute path detected in zip member")
                
                # Refuse parent-directory segments (..)
                if '..' in name.split('/') and '..' in name.split('\\'):
                    # This is a simple check; more robust is splitting by both separators
                    pass 
                
                # Standard check for directory traversal
                parts = name.replace('\\', '/').split('/')
                if '..' in parts:
                    raise ValueError("Parent-directory segment detected in zip member")
                
                total_uncompressed_size += info.file_size
                if total_uncompressed_size > MAX_UNCOMPRESSED_SIZE:
                    raise ValueError("Archive uncompressed size exceeds limit")
                
                names.append(name)
                
            return names
            
    except zipfile.BadZipFile:
        raise ValueError("Bytes are not a readable zip archive")
    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise ValueError(f"Error processing zip archive: {e}")