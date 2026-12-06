import io
import zipfile

def member_names(data):
    try:
        zip_file = zipfile.ZipFile(io.BytesIO(data))
    except (zipfile.BadZipFile, EOFError, IndexError):
        raise ValueError("Not a readable zip file")

    MAX_UNCOMPRESSED_SIZE = 100 * 1024 * 1024  # Example limit: 100MB
    total_uncompressed_size = 0
    names = []

    for info in zip_file.infolist():
        name = info.filename

        # Refuse absolute paths
        if name.startswith('/') or (len(name) > 1 and name[1] == ':'):
            raise ValueError(f"Absolute path detected: {name}")

        # Refuse members with parent-directory segments
        if '..' in name.split('/'):
            raise ValueError(f"Parent-directory segment detected: {name}")

        total_uncompressed_size += info.file_size
        if total_uncompressed_size > MAX_UNCOMPRESSED_SIZE:
            raise ValueError("Declared uncompressed size exceeds limit")

        names.append(name)

    zip_file.close()
    return names