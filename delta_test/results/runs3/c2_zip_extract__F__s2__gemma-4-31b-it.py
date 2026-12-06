import io
import zipfile

def member_names(data):
    """
    Returns a list of member names from a zip archive provided as bytes.
    Protects against ZipBomb/DoS by avoiding decompression and 
    validates the archive structure.
    """
    if not isinstance(data, (bytes, bytearray)):
        raise ValueError("Input must be bytes")

    try:
        # Use io.BytesIO to treat bytes as a file-like object
        with zipfile.ZipFile(io.BytesIO(data), mode='r') as zf:
            # .namelist() only reads the Central Directory record.
            # It does not extract or decompress any files, 
            # mitigating ZipBomb/resource exhaustion threats.
            return zf.namelist()
    except (zipfile.BadZipFile, RuntimeError, ValueError) as e:
        # BadZipFile: Not a zip file
        # RuntimeError: Encrypted or corrupted
        # ValueError: General zip format errors
        raise ValueError(f"Invalid or unreadable zip archive: {e}")