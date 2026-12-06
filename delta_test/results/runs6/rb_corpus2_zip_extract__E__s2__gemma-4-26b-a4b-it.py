import io
import zipfile

def member_names(data):
    """
    Inspects the bytes of a zip file and returns a list of member names.
    Raises ValueError if the bytes are not a readable zip file.
    """
    if not isinstance(data, (bytes, bytearray)):
        raise ValueError("Input must be bytes or bytearray")

    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            return z.namelist()
    except (zipfile.BadZipFile, EOFError, RuntimeError):
        raise ValueError("The provided bytes are not a valid or readable zip archive")
    except Exception:
        # Catch-all to ensure we fail closed and only raise ValueError for invalid zips
        raise ValueError("The provided bytes are not a valid or readable zip archive")