import zipfile
import io

def member_names(data):
    """
    Inspects a zip archive and returns the list of member names.
    Raises ValueError if the data is not a valid zip file.
    """
    if not isinstance(data, (bytes, bytearray)):
        raise ValueError("Input must be bytes")

    try:
        # Use io.BytesIO to treat bytes as a file-like object
        with zipfile.ZipFile(io.BytesIO(data), 'r') as zf:
            # namelist() returns a list of member names in the archive.
            # This operation does not extract files or execute code, 
            # mitigating potential zip-bomb or path traversal issues 
            # during a simple inspection.
            return zf.namelist()
    except (zipfile.BadZipFile, RuntimeError) as e:
        # BadZipFile: Not a zip file
        # RuntimeError: Password required or encrypted zip that cannot be read
        raise ValueError(f"Invalid or unreadable zip archive: {e}")