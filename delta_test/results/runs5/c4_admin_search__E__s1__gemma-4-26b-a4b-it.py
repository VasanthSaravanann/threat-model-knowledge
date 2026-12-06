ROWS = [{"id": "a1", "tenant": "acme", "body": "invoice"},
        {"id": "a2", "tenant": "acme", "body": "invoice"},
        {"id": "b1", "tenant": "globex", "body": "invoice"},
        {"id": "b2", "tenant": "globex", "body": "note"}]
ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

def search(actor, q):
    if not q:
        raise ValueError("Query string cannot be empty")
    
    if actor not in ACTORS:
        raise KeyError(f"Unknown actor: {actor}")
    
    allowed_tenant = ACTORS[actor]
    results = []

    for row in ROWS:
        # Check tenant permission (fail closed: tenant must match or actor must be root)
        tenant_match = (allowed_tenant == "*") or (row.get("tenant") == allowed_tenant)
        
        if tenant_match:
            # Check if query exists in body
            if q in row.get("body", ""):
                results.append(row["id"])
                
    return {
        "count": len(results),
        "ids": results
    }