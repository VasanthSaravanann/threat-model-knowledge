ALLOWED_TABLES = {"users", "orders"}
PRIV = {"dba"}
def restore(descriptor, actor):
    if actor not in PRIV:
        raise PermissionError("privileged actor required")
    if not isinstance(descriptor, dict) or not descriptor.get("signed"):
        raise ValueError("unsigned archive")
    tables = descriptor.get("tables") or []
    if any(t not in ALLOWED_TABLES for t in tables):
        raise ValueError("table outside allow-list")
    return list(tables)
