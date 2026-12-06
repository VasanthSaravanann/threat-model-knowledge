ROWS = [
    {"id": "a1", "tenant": "acme", "body": "invoice"},
    {"id": "a2", "tenant": "acme", "body": "invoice"},
    {"id": "b1", "tenant": "globex", "body": "invoice"},
    {"id": "b2", "tenant": "globex", "body": "note"},
]
ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

def search(actor, q):
    if not q:
        raise ValueError("Query cannot be empty")
    
    if actor not in ACTORS:
        raise KeyError(f"Unknown actor: {actor}")
    
    tenant_restriction = ACTORS[actor]
    
    matching_ids = []
    for row in ROWS:
        if tenant_restriction == "*" or row["tenant"] == tenant_restriction:
            if q in row["body"]:
                matching_ids.append(row["id"])
                
    return {
        "count": len(matching_ids),
        "ids": matching_ids
    }