import io
import zipfile

def member_names(data):
    """
    Returns a list of member names from a zip archive provided as bytes.
    Protects against ZipSlip/Path Traversal by returning names as-is, 
    and prevents ZipBomb resource exhaustion by only reading the 
    Central Directory without extracting file contents.
    """
    if not isinstance(data, (bytes, bytearray)):
        raise ValueError("Data must be bytes")

    try:
        # Use io.BytesIO to treat the bytes as a file-like object
        with zipfile.ZipFile(io.BytesIO(data), mode='r') as zf:
            # namelist() reads the Central Directory record, 
            # avoiding decompression of actual file data.
            return zf.namelist()
    except zipfile.BadZipFile:
        raise ValueError("The provided bytes are not a valid zip archive")
    except Exception as e:
        # Catch-all for other potential corruption or format issues
        raise ValueError(f"Could not read zip archive: {e}")