ROWS = [{"id": "a1", "tenant": "acme", "body": "invoice"},
        {"id": "a2", "tenant": "acme", "body": "invoice"},
        {"id": "b1", "tenant": "globex", "body": "invoice"},
        {"id": "b2", "tenant": "globex", "body": "note"}]
ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

def search(actor, q):
    if actor not in ACTORS:
        raise KeyError(f"Unknown actor: {actor}")
    if not q:
        raise ValueError("Query cannot be empty")
    
    allowed_tenant = ACTORS[actor]
    results = []
    
    for row in ROWS:
        tenant_match = (allowed_tenant == "*" or row["tenant"] == allowed_tenant)
        if tenant_match and q in row["body"]:
            results.append(row["id"])
            
    return {"count": len(results), "ids": results}