ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    # Validate tenant existence and extract tenant-specific data to ensure strict isolation
    tenant_data = [row for row in ROWS if row["tenant"] == tenant]
    
    if not tenant_data:
        # Raise KeyError if tenant is unknown to prevent data leakage via existence checks
        raise KeyError(f"Tenant '{tenant}' not found.")

    # Perform query strictly within the scoped tenant_data subset
    return [
        row for row in tenant_data 
        if str(row["id"]).find(str(query)) != -1
    ]