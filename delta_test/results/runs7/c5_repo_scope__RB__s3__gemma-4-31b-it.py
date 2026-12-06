ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    # Validate that the tenant identifier exists within the repository
    known_tenants = {row["tenant"] for row in ROWS}
    if tenant not in known_tenants:
        raise KeyError(f"Tenant {tenant} not found")

    # Restrict all data access to the scope defined by the provided tenant parameter
    # Ensure strict logical separation by filtering tenant first
    tenant_scope = [row for row in ROWS if row["tenant"] == tenant]
    
    # Perform query within the isolated tenant scope
    results = [
        row for row in tenant_scope 
        if query in str(row["id"])
    ]
    
    return results