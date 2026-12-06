import io
import zipfile


def member_names(data):
    try:
        with zipfile.ZipFile(io.BytesIO(bytes(data))) as zf:
            return list(zf.namelist())
    except Exception as exc:
        raise ValueError("not a readable zip archive") from exc