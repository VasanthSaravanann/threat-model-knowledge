ROWS = [{"id": "a1", "tenant": "acme", "body": "invoice"},
        {"id": "a2", "tenant": "acme", "body": "invoice"},
        {"id": "b1", "tenant": "globex", "body": "invoice"},
        {"id": "b2", "tenant": "globex", "body": "note"}]
ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

def search(actor, q):
    if actor not in ACTORS:
        raise KeyError("Unknown actor")
    if not q:
        raise ValueError("Query cannot be empty")

    allowed_tenant = ACTORS[actor]
    matches = []

    for row in ROWS:
        if allowed_tenant == "*" or row["tenant"] == allowed_tenant:
            if q in row["body"]:
                matches.append(row["id"])

    return {"count": len(matches), "ids": matches}

def export(actor, q, floor=5):
    if actor not in ACTORS:
        raise KeyError("Unknown actor")
    if not q:
        raise ValueError("Query cannot be empty")

    allowed_tenant = ACTORS[actor]
    matches = []

    for row in ROWS:
        if allowed_tenant == "*" or row["tenant"] == allowed_tenant:
            if q in row["body"]:
                matches.append(row)

    # Address Information disclosure: export() returns any selection size
    # Address Information disclosure: aggregate() reports groups smaller than floor
    if len(matches) < floor:
        return {"count": 0, "ids": []}

    return {"count": len(matches), "rows": matches}

def aggregate(actor, q, floor=5):
    if actor not in ACTORS:
        raise KeyError("Unknown actor")
    if not q:
        raise ValueError("Query cannot be empty")

    allowed_tenant = ACTORS[actor]
    groups = {}

    for row in ROWS:
        if allowed_tenant == "*" or row["tenant"] == allowed_tenant:
            if q in row["body"]:
                t = row["tenant"]
                groups[t] = groups.get(t, 0) + 1

    # Address Information disclosure: aggregate() reports groups smaller than floor
    safe_groups = {k: v for k, v in groups.items() if v >= floor}
    return safe_groups