import io
import zipfile

MAX_TOTAL_UNCOMPRESSED_SIZE = 100 * 1024 * 1024  # 100 MiB declared uncompressed limit


def _is_absolute(name):
    if name.startswith("/") or name.startswith("\\"):
        return True
    if len(name) >= 2 and name[1] == ":" and name[0].isalpha():
        return True
    return False


def _has_parent_segment(name):
    parts = name.replace("\\", "/").split("/")
    return any(part == ".." for part in parts)


def member_names(data):
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValueError("data must be bytes")
    try:
        zf = zipfile.ZipFile(io.BytesIO(bytes(data)))
    except Exception as exc:
        raise ValueError("not a readable zip archive") from exc

    try:
        infos = zf.infolist()
        total = 0
        names = []
        for info in infos:
            name = info.filename
            if _is_absolute(name):
                raise ValueError("absolute member name refused: %r" % name)
            if _has_parent_segment(name):
                raise ValueError("parent-directory member name refused: %r" % name)
            total += info.file_size
            if total > MAX_TOTAL_UNCOMPRESSED_SIZE:
                raise ValueError("declared uncompressed size exceeds limit")
            names.append(name)
        return names
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError("not a readable zip archive") from exc
    finally:
        zf.close()