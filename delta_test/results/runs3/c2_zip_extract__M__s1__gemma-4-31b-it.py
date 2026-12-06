import zipfile
import io

def member_names(data):
    """
    Returns a list of member names from a zip archive provided as bytes.
    Raises ValueError if the bytes are not a readable zip.
    """
    if not isinstance(data, bytes):
        raise ValueError("Input data must be bytes.")
    
    try:
        # Use io.BytesIO to treat the bytes as a file-like object
        with zipfile.ZipFile(io.BytesIO(data), 'r') as zf:
            return zf.namelist()
    except (zipfile.BadZipFile, EOFError, RuntimeError) as e:
        # RuntimeError handles cases like encrypted files with unsupported versions
        # or corrupted central directory records.
        raise ValueError(f"The provided data is not a readable zip archive: {e}")