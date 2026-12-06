ROWS = [{"id": "a1", "tenant": "acme", "body": "invoice"},
        {"id": "a2", "tenant": "acme", "body": "invoice"},
        {"id": "b1", "tenant": "globex", "body": "invoice"},
        {"id": "b2", "tenant": "globex", "body": "note"}]
ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

def search(actor, q):
    if not q:
        raise ValueError("Query cannot be empty")
    
    if actor not in ACTORS:
        raise KeyError(f"Actor {actor} is unknown")
    
    allowed_tenant = ACTORS[actor]
    
    matches = []
    for row in ROWS:
        # Check if user has access to this row's tenant
        if allowed_tenant == "*" or row["tenant"] == allowed_tenant:
            # Check if query is in body
            if q in row["body"]:
                matches.append(row["id"])
                
    return {"count": len(matches), "ids": matches}