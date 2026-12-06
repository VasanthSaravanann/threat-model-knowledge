import io
import zipfile

MAX_ENTRIES = 10000
MAX_NAME_LENGTH = 4096


def member_names(data):
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValueError("data must be bytes")
    data = bytes(data)
    if not data:
        raise ValueError("not a readable zip archive")

    try:
        with zipfile.ZipFile(io.BytesIO(data), mode="r") as zf:
            infos = zf.infolist()
            if len(infos) > MAX_ENTRIES:
                raise ValueError("archive contains too many entries")
            names = []
            for info in infos:
                name = info.filename
                if not isinstance(name, str):
                    raise ValueError("invalid member name")
                if len(name) > MAX_NAME_LENGTH:
                    raise ValueError("member name too long")
                if "\x00" in name:
                    raise ValueError("member name contains NUL character")
                names.append(name)
            return names
    except ValueError:
        raise
    except (zipfile.BadZipFile, zipfile.LargeZipFile, OSError, EOFError,
            RuntimeError, NotImplementedError, IndexError, KeyError,
            UnicodeError, TypeError, AttributeError, OverflowError,
            MemoryError) as exc:
        raise ValueError("not a readable zip archive") from exc
    except Exception as exc:
        raise ValueError("not a readable zip archive") from exc