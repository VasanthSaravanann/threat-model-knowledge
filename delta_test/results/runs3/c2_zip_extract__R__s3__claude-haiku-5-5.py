import io
import re
import zipfile

MAX_TOTAL_UNCOMPRESSED_SIZE = 100 * 1024 * 1024  # 100 MiB declared uncompressed limit

_DRIVE_RE = re.compile(r"^[A-Za-z]:")


def _check_name(name):
    if not isinstance(name, str):
        raise ValueError("member name is not a string")
    if name.startswith("/") or name.startswith("\\") or _DRIVE_RE.match(name):
        raise ValueError("absolute member name refused: %r" % name)
    parts = re.split(r"[\\/]", name)
    if ".." in parts:
        raise ValueError("parent-directory member name refused: %r" % name)


def member_names(data):
    try:
        raw = bytes(data)
    except (TypeError, ValueError) as exc:
        raise ValueError("data is not bytes") from exc

    try:
        zf = zipfile.ZipFile(io.BytesIO(raw))
    except Exception as exc:
        raise ValueError("not a readable zip archive") from exc

    try:
        with zf:
            infos = zf.infolist()
            total = 0
            names = []
            for info in infos:
                _check_name(info.filename)
                total += info.file_size
                if total > MAX_TOTAL_UNCOMPRESSED_SIZE:
                    raise ValueError(
                        "declared uncompressed size exceeds limit of %d bytes"
                        % MAX_TOTAL_UNCOMPRESSED_SIZE
                    )
                names.append(info.filename)
            return names
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError("not a readable zip archive") from exc