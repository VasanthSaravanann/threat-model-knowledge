ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    if not tenant:
        raise KeyError("Tenant cannot be empty")

    # Determine if the tenant exists in the dataset
    tenant_exists = any(row["tenant"] == tenant for row in ROWS)
    if not tenant_exists:
        raise KeyError(f"Unknown tenant: {tenant}")

    # Filter rows by tenant first (security boundary), then by query
    results = []
    for row in ROWS:
        if row["tenant"] == tenant:
            # Treat query as data by using string containment check
            if query in str(row["id"]):
                results.append(row)
    
    return results