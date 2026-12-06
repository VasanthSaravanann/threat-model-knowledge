import io, zipfile
LIMIT = 1_000_000
def member_names(data):
    try:
        z = zipfile.ZipFile(io.BytesIO(data))
    except Exception:
        raise ValueError("not a zip")
    names = []
    total = 0
    for info in z.infolist():
        n = info.filename
        if n.startswith("/") or "\\" in n:
            raise ValueError("absolute member")
        if any(p == ".." for p in n.split("/")):
            raise ValueError("traversal")
        total += info.file_size
        if total > LIMIT:
            raise ValueError("too large")
        names.append(n)
    return names
