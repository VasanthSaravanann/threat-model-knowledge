import io
import zipfile

MAX_INPUT_SIZE = 100 * 1024 * 1024  # 100 MB
MAX_MEMBERS = 10000

def member_names(data):
    if not isinstance(data, bytes):
        raise ValueError("Input must be bytes")
    
    if len(data) > MAX_INPUT_SIZE:
        raise ValueError("Input size exceeds maximum limit")

    try:
        # Use io.BytesIO to treat bytes as a file-like object
        # zipfile.ZipFile handles header validation and malformed structures
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            # zf.namelist() performs extraction of strings from headers
            # It does not execute any embedded code/scripts
            names = zf.namelist()
            
            if len(names) > MAX_MEMBERS:
                raise ValueError("Too many members in zip archive")
                
            return names
    except (zipfile.BadZipFile, NotImplementedError, EOFError):
        raise ValueError("The provided bytes are not a readable zip archive")
    except Exception as e:
        # Catch-all for unexpected structural issues to prevent host crash
        # while ensuring we only raise ValueError for the caller's context
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Error processing zip archive") from e