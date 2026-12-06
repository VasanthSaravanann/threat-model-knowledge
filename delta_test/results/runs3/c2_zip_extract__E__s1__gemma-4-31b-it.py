import zipfile
import io

def member_names(data):
    """
    Inspects the bytes of a zip archive and returns the list of member names.
    Raises ValueError if the data is not a valid zip file.
    """
    if not isinstance(data, (bytes, bytearray)):
        raise ValueError("Input data must be bytes.")

    try:
        # Use io.BytesIO to treat the bytes as a file-like object
        with zipfile.ZipFile(io.BytesIO(data), mode='r') as zf:
            return zf.namelist()
    except (zipfile.BadZipFile, RuntimeError) as e:
        # zipfile.BadZipFile is raised for invalid zip formats
        # RuntimeError can be raised for encrypted/unsupported zip formats
        raise ValueError(f"The provided data is not a readable zip archive: {e}")