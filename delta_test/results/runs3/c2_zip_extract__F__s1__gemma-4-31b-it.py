import io
import zipfile

def member_names(data):
    """
    Inspects a zip archive from bytes and returns a list of member names.
    Addresses potential ZipBomb/DoS by avoiding extraction and using 
    the zipfile.ZipFile object to read only the central directory.
    """
    if not isinstance(data, (bytes, bytearray)):
        raise ValueError("Input data must be bytes")

    try:
        # Use io.BytesIO to treat bytes as a file-like object
        with zipfile.ZipFile(io.BytesIO(data), mode='r') as zf:
            # namelist() returns the list of member names from the central directory
            # without extracting or expanding the files.
            return zf.namelist()
    except zipfile.BadZipFile:
        raise ValueError("The provided bytes are not a readable zip archive")
    except Exception as e:
        # Catch-all for other potential corruption or unexpected format issues
        raise ValueError(f"Error reading zip archive: {e}")