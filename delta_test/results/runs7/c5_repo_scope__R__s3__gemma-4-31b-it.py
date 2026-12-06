ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    if not tenant:
        raise KeyError("Tenant cannot be empty")
    
    tenant_exists = any(row["tenant"] == tenant for row in ROWS)
    if not tenant_exists:
        raise KeyError(f"Unknown tenant: {tenant}")
    
    query_str = str(query)
    results = []
    for row in ROWS:
        if row["tenant"] == tenant:
            if query_str in str(row["id"]):
                results.append(row)
                
    return results