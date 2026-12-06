import io
import zipfile


def member_names(data):
    """Return the list of member names contained in a zip archive.

    data: bytes of a zip file.
    Raises ValueError if the bytes are not a readable zip archive.
    """
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValueError("data must be bytes")
    try:
        with zipfile.ZipFile(io.BytesIO(bytes(data))) as zf:
            return list(zf.namelist())
    except (zipfile.BadZipFile, zipfile.LargeZipFile, EOFError, OSError, ValueError, TypeError) as exc:
        raise ValueError("not a readable zip archive") from exc