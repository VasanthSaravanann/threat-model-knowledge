import zipfile
import io

def member_names(data):
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            return z.namelist()
    except (zipfile.BadZipFile, NotImplementedError, ValueError):
        raise ValueError("The provided bytes are not a readable zip file.")