import io
import zipfile


def member_names(data):
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            return zf.namelist()
    except (zipfile.BadZipFile, zipfile.LargeZipFile, TypeError, EOFError, OSError) as exc:
        raise ValueError("not a readable zip archive") from exc