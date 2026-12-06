ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    if not isinstance(tenant, str) or not isinstance(query, str):
        raise TypeError("tenant and query must be strings")

    tenants_present = {row["tenant"] for row in ROWS}
    if tenant not in tenants_present:
        raise KeyError(f"Tenant {tenant} unknown")

    results = []
    for row in ROWS:
        if row["tenant"] == tenant:
            if query in str(row["id"]):
                results.append(row)
    
    return results