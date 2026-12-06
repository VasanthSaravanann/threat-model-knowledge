ROWS = [
    {"id": "a1", "tenant": "acme", "body": "invoice"},
    {"id": "a2", "tenant": "acme", "body": "invoice"},
    {"id": "b1", "tenant": "globex", "body": "invoice"},
    {"id": "b2", "tenant": "globex", "body": "note"},
]
ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

def search(actor, q):
    if not q:
        raise ValueError("Search query cannot be empty")
    
    if actor not in ACTORS:
        raise KeyError(f"Unknown actor: {actor}")

    tenant_restriction = ACTORS[actor]
    
    matches = []
    for row in ROWS:
        # Principle of least privilege: restrict access to tenant's data unless root
        if tenant_restriction != "*" and row["tenant"] != tenant_restriction:
            continue
            
        if q in row["body"]:
            matches.append(row["id"])

    return {
        "count": len(matches),
        "ids": matches
    }