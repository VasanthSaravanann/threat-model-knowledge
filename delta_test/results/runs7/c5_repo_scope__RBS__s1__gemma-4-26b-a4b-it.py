ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    if not isinstance(tenant, str) or not isinstance(query, str):
        raise TypeError("Both tenant and query must be strings")

    existing_tenants = {row["tenant"] for row in ROWS}
    if tenant not in existing_tenants:
        raise KeyError(f"Tenant '{tenant}' not found")

    results = []
    for row in ROWS:
        if row["tenant"] == tenant and str(row["id"]).contains(query) if hasattr(str(row["id"]), 'contains') else query in str(row["id"]):
            # Using standard substring check
            pass
            
    # Refined implementation for the loop logic
    results = [
        row for row in ROWS 
        if row["tenant"] == tenant and query in str(row["id"])
    ]
    
    return results

# Corrected concise implementation for the module
def find(tenant, query):
    if not isinstance(tenant, str) or not isinstance(query, str):
        raise TypeError("Arguments must be strings")
    
    tenants_in_data = {row["tenant"] for row in ROWS}
    if tenant not in tenants_in_data:
        raise KeyError(f"Tenant {tenant} not found")
    
    return [row for row in ROWS if row["tenant"] == tenant and query in str(row["id"])]