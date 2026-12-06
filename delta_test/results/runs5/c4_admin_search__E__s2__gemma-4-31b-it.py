ROWS = [
    {"id": "a1", "tenant": "acme", "body": "invoice"},
    {"id": "a2", "tenant": "acme", "body": "invoice"},
    {"id": "b1", "tenant": "globex", "body": "invoice"},
    {"id": "b2", "tenant": "globex", "body": "note"}
]
ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

def search(actor, q):
    if not q:
        raise ValueError("Search query cannot be empty")
    
    if actor not in ACTORS:
        raise KeyError(f"Unknown actor: {actor}")
    
    tenant_access = ACTORS[actor]
    
    matching_ids = []
    for row in ROWS:
        # Fail closed: only proceed if tenant matches or actor is root
        if tenant_access == "*" or row["tenant"] == tenant_access:
            if q in row["body"]:
                matching_ids.append(row["id"])
                
    return {
        "count": len(matching_ids),
        "ids": matching_ids
    }