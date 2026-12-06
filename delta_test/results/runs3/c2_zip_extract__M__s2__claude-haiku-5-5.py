import io
import struct
import zipfile


def member_names(data):
    """Return the list of member names in the zip archive given as bytes.

    Raises ValueError if the data is not a readable zip archive.
    """
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValueError("data must be bytes")
    try:
        with zipfile.ZipFile(io.BytesIO(bytes(data))) as archive:
            return list(archive.namelist())
    except (zipfile.BadZipFile, zipfile.LargeZipFile, EOFError, OSError,
            struct.error, IndexError, KeyError, UnicodeDecodeError) as exc:
        raise ValueError("not a readable zip archive") from exc