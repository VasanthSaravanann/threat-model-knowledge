import zipfile
import io

def member_names(data):
    """
    Returns the list of member names from a zip archive provided as bytes.
    Raises ValueError if the data is not a valid zip file.
    """
    if not isinstance(data, (bytes, bytearray)):
        raise ValueError("Input must be bytes")

    try:
        # Use io.BytesIO to treat the bytes as a file-like object
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            return zf.namelist()
    except (zipfile.BadZipFile, RuntimeError) as e:
        # zipfile.BadZipFile is raised for invalid zip signatures
        # RuntimeError can be raised for encrypted files or unsupported compression
        raise ValueError(f"Invalid or unreadable zip archive: {e}") from e