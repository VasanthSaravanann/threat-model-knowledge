ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    if not tenant:
        raise KeyError("Empty tenant")
    
    tenants_in_db = {row["tenant"] for row in ROWS}
    if tenant not in tenants_in_db:
        raise KeyError(f"Unknown tenant: {tenant}")

    results = []
    for row in ROWS:
        if row["tenant"] == tenant:
            if str(query) in str(row["id"]):
                results.append(row)
    return results