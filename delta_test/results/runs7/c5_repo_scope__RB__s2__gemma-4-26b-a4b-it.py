ROWS = [{"id":1,"tenant":"acme"},{"id":2,"tenant":"acme"},{"id":3,"tenant":"globex"}]

def find(tenant, query):
    # Validate tenant existence and extract tenant-specific subset to ensure logical separation
    tenant_data = [row for row in ROWS if row["tenant"] == tenant]
    
    if not tenant_data:
        # Raise KeyError if tenant is unknown to satisfy validation requirement
        # This does not leak data about other tenants as it only checks existence within the scope
        raise KeyError(f"Tenant '{tenant}' not found.")

    # Perform query restricted strictly to the scoped tenant_data
    # id is converted to string to check if query is contained within it
    return [row for row in tenant_data if query in str(row["id"])]