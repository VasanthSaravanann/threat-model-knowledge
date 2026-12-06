ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    if not isinstance(tenant, str) or not isinstance(query, str):
        raise TypeError("Both tenant and query must be strings")

    tenants_in_rows = {row["tenant"] for row in ROWS}
    if tenant not in tenants_in_rows:
        raise KeyError(f"Tenant '{tenant}' not found")

    results = []
    for row in ROWS:
        if row["tenant"] == tenant and query in str(row["id"]):
            results.append(row)
            
    return results