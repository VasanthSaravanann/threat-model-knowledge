ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    # Validate that the tenant identifier exists within the repository
    tenants = {row["tenant"] for row in ROWS}
    if tenant not in tenants:
        raise KeyError(f"Tenant {tenant} not found")

    # Restrict all data access to the scope defined by the provided tenant parameter
    # Ensuring strict logical separation and preventing cross-tenant data leakage
    results = []
    for row in ROWS:
        if row["tenant"] == tenant:
            # Perform query operation only on data belonging to the specified tenant
            if query in str(row["id"]):
                results.append(row)
    
    return results