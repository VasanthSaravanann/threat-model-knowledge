ROWS = [{"id":1,"tenant":"acme"},{"id":2,"tenant":"acme"},{"id":3,"tenant":"globex"}]

def find(tenant, query):
    tenants_in_data = {row["tenant"] for row in ROWS}
    
    if not tenant or tenant not in tenants_in_data:
        raise KeyError(f"Tenant '{tenant}' is unknown or invalid.")

    results = []
    for row in ROWS:
        if row["tenant"] == tenant:
            if str(query) in str(row["id"]):
                results.append(row)
    
    return results