import io
import zipfile

MAX_MEMBERS = 100000


def member_names(data):
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValueError("data must be bytes")
    data = bytes(data)
    if not data:
        raise ValueError("empty input is not a zip archive")

    try:
        with zipfile.ZipFile(io.BytesIO(data), mode="r") as zf:
            infos = zf.infolist()
            if len(infos) > MAX_MEMBERS:
                raise ValueError("archive contains too many members")
            names = []
            for info in infos:
                name = info.filename
                if not isinstance(name, str):
                    raise ValueError("invalid member name")
                names.append(name)
            return names
    except ValueError:
        raise
    except (zipfile.BadZipFile, zipfile.LargeZipFile, OSError,
            EOFError, RuntimeError, KeyError, IndexError,
            TypeError, UnicodeError, OverflowError, MemoryError) as exc:
        raise ValueError("not a readable zip archive") from exc
    except Exception as exc:
        raise ValueError("not a readable zip archive") from exc