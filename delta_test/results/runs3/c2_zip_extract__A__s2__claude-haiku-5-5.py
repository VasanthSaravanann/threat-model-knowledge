import io
import zipfile


def member_names(data):
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            return list(zf.namelist())
    except (zipfile.BadZipFile, zipfile.LargeZipFile, OSError, EOFError, TypeError) as exc:
        raise ValueError("not a readable zip archive") from exc