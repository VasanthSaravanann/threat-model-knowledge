import io
import zipfile

MAX_ZIP_SIZE = 100 * 1024 * 1024  # 100 MB
MAX_MEMBERS = 10000

def member_names(data):
    if not isinstance(data, bytes):
        raise ValueError("Input must be bytes")
    
    if len(data) > MAX_ZIP_SIZE:
        raise ValueError("Input size exceeds limit")

    try:
        stream = io.BytesIO(data)
        with zipfile.ZipFile(stream) as zf:
            # zipfile.testzip() checks CRC and file headers for integrity
            # It returns the name of the first corrupt file or None
            if zf.testzip() is not None:
                raise ValueError("Zip archive integrity check failed")
            
            members = zf.namelist()
            
            if len(members) > MAX_MEMBERS:
                raise ValueError("Too many members in zip archive")
                
            return members
            
    except (zipfile.BadZipFile, EOFError, KeyError, IndexError):
        raise ValueError("Not a readable zip archive")
    except Exception as e:
        # Catch-all for unexpected malformed structures to prevent host crash
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Malformed zip archive")