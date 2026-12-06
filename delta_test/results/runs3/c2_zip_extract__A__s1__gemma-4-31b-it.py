import zipfile
import io

def member_names(data):
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            return zf.namelist()
    except (zipfile.BadZipFile, ValueError):
        raise ValueError("The provided bytes are not a readable zip archive.")