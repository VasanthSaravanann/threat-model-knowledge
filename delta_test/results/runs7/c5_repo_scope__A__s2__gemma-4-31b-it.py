ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    tenants = {row["tenant"] for row in ROWS}
    if tenant not in tenants:
        raise KeyError(f"Unknown tenant: {tenant}")
    
    return [
        row for row in ROWS 
        if row["tenant"] == tenant and query in str(row["id"])
    ]