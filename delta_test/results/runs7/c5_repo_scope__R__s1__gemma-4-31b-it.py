ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    if not tenant:
        raise KeyError("Tenant cannot be empty")

    # Verify tenant exists in the dataset to satisfy "unknown tenant" requirement
    tenant_exists = any(row["tenant"] == tenant for row in ROWS)
    if not tenant_exists:
        raise KeyError(f"Unknown tenant: {tenant}")

    # Filter rows by tenant first (security boundary), then by query as data
    return [
        row for row in ROWS 
        if row["tenant"] == tenant and query in str(row["id"])
    ]