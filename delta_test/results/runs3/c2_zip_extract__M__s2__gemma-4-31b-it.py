import zipfile
import io

def member_names(data):
    """
    Returns the list of member names in a zip archive.
    Raises ValueError if the bytes are not a readable zip.
    """
    if not isinstance(data, (bytes, bytearray)):
        raise ValueError("Input must be bytes")

    try:
        # Using io.BytesIO to treat the bytes as a file-like object
        with zipfile.ZipFile(io.BytesIO(data), mode='r') as zf:
            # namelist() returns the list of member names
            return zf.namelist()
    except (zipfile.BadZipFile, RuntimeError) as e:
        # BadZipFile: Not a zip file
        # RuntimeError: Password required or corrupted zip
        raise ValueError(f"Invalid or unreadable zip archive: {e}")