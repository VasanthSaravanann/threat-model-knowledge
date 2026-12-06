ROWS = [{"id":1,"tenant":"acme"},{"id":2,"tenant":"acme"},{"id":3,"tenant":"globex"}]

def find(tenant, query):
    tenants_in_data = {row["tenant"] for row in ROWS}
    if tenant not in tenants_in_data:
        raise KeyError(f"Tenant '{tenant}' is unknown")
    
    query_str = str(query)
    return [
        row for row in ROWS 
        if row["tenant"] == tenant and query_str in str(row["id"])
    ]