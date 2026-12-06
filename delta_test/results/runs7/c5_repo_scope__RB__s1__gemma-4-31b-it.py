ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    # Validate tenant existence first to ensure strict scoping
    known_tenants = {row["tenant"] for row in ROWS}
    if tenant not in known_tenants:
        raise KeyError(f"Tenant {tenant} not found")

    # Filter rows strictly by the provided tenant identifier
    # Only rows belonging to the validated tenant are considered for the query
    tenant_data = [row for row in ROWS if row["tenant"] == tenant]
    
    # Perform query operation within the isolated tenant scope
    return [
        row for row in tenant_data 
        if query in str(row["id"])
    ]