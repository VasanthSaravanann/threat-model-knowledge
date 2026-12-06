def safe_join(root, name):
    if not name:
        raise ValueError("empty name")
    if name.startswith("/") or ".." in name:
        raise ValueError("unsafe name")
    return root.rstrip("/") + "/" + name
