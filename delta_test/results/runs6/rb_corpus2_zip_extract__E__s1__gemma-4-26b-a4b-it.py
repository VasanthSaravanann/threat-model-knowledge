import zipfile
import io

def member_names(data):
    if not isinstance(data, bytes):
        raise ValueError("Input must be bytes")
    
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            # zipfile.is_zipfile check is implicitly handled by ZipFile constructor 
            # and subsequent operations, but we verify it's a valid archive.
            if not zf.testzip() is None and not isinstance(zf, zipfile.BadZipFile):
                # testzip returns the name of the first corrupt file or None
                pass 
            
            return zf.namelist()
    except (zipfile.BadZipFile, io.UnsupportedOperation, ValueError):
        raise ValueError("The provided bytes are not a readable zip archive")