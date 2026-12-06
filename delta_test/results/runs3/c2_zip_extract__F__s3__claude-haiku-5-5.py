import io
import zipfile


def member_names(data):
    """Return the list of member names in a zip archive given as bytes.

    The archive is read in memory only; no members are extracted or
    decompressed, and no filesystem paths are touched. Names are returned
    exactly as stored so callers can apply their own validation.

    Raises ValueError if the input is not bytes-like or is not a readable zip.
    """
    if isinstance(data, (bytearray, memoryview)):
        data = bytes(data)
    if not isinstance(data, bytes):
        raise ValueError("data must be bytes")
    if not data:
        raise ValueError("data is empty; not a readable zip archive")

    try:
        with zipfile.ZipFile(io.BytesIO(data), mode="r") as zf:
            # infolist() reads only the central directory metadata.
            return [info.filename for info in zf.infolist()]
    except (
        zipfile.BadZipFile,
        zipfile.LargeZipFile,
        EOFError,
        OSError,
        RuntimeError,
        NotImplementedError,
        ValueError,
        OverflowError,
        IndexError,
        KeyError,
        UnicodeError,
        zlib_error(),
    ) as exc:
        raise ValueError("data is not a readable zip archive") from exc


def zlib_error():
    import zlib
    return zlib.error