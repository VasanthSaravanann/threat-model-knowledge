import zipfile
import io

def member_names(data):
    """
    Inspects the bytes of a zip archive and returns the list of member names.
    Raises ValueError if the bytes are not a readable zip.
    """
    if not isinstance(data, bytes):
        raise ValueError("Input must be bytes")

    try:
        # Wrap bytes in BytesIO to make it a file-like object for zipfile
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            return zf.namelist()
    except (zipfile.BadZipFile, RuntimeError) as e:
        # RuntimeError is raised for password-protected files or unsupported compression
        raise ValueError(f"Invalid or unreadable zip archive: {e}")